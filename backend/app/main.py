from pathlib import Path

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException,
    Depends
)

from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy.orm import Session

from sqlalchemy import func

from app.database import engine, Base, get_db

from app import models

from app.schemas import AskRequest, AskResponse

from app.services.document_parser import (
    extract_pdf,
    extract_markdown
)

from app.services.chunker import chunk_pages

from app.services.document_storage import store_chunks

from app.services.retrieval import retrieve_chunks

from app.services.answer import generate_answer

from app.services.citations import build_citations


# Create the database tables if they do not exist.
Base.metadata.create_all(bind=engine)


app = FastAPI(

    title="DocuQuery",

    description="Citation-backed document question answering"
)


# Allow the React development server to communicate with FastAPI.
app.add_middleware(

    CORSMiddleware,

    allow_origins=["http://localhost:5173"],

    allow_credentials=False,

    allow_methods=["*"],

    allow_headers=["*"]
)


@app.get("/")
def home():

    return {
        "message": "DocuQuery API is running"
    }


# ------------------------------------------------------------
# DOCUMENT UPLOAD
# ------------------------------------------------------------

@app.post("/upload")
def upload_document(

    file: UploadFile = File(...),

    db: Session = Depends(get_db)
):

    filename = file.filename or ""

    extension = Path(filename).suffix.lower()

    # Only accept PDF and Markdown files.
    if extension not in (".pdf", ".md", ".markdown"):

        raise HTTPException(
            status_code=400,
            detail="Only PDF and Markdown files are supported."
        )

    file_bytes = file.file.read()

    if not file_bytes:

        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    # Limit uploads to 10 MB.
    if len(file_bytes) > 10 * 1024 * 1024:

        raise HTTPException(
            status_code=413,
            detail="Maximum file size is 10 MB."
        )

    try:

        # Extract text according to the file type.
        if extension == ".pdf":

            pages = extract_pdf(file_bytes)

            source = "pdf"

        else:

            pages = extract_markdown(file_bytes)

            source = "markdown"

        if not pages:

            raise HTTPException(
                status_code=422,
                detail="No extractable text was found."
            )

        # Divide extracted text into chunks.
        chunks = chunk_pages(pages)

        if not chunks:

            raise HTTPException(
                status_code=422,
                detail="The document did not contain usable text."
            )

        # Generate embeddings and store the chunks.
        count = store_chunks(
            db,
            filename,
            source,
            chunks
        )

        return {

            "message": "Document processed successfully.",

            "filename": filename,

            "chunks_stored": count
        }

    except HTTPException:

        raise

    except Exception:

        db.rollback()

        raise HTTPException(
            status_code=503,
            detail="Document processing failed. Please try again."
        )


# ------------------------------------------------------------
# QUESTION ANSWERING
# ------------------------------------------------------------

@app.post("/ask", response_model=AskResponse)
def ask_question(

    request: AskRequest,

    db: Session = Depends(get_db)
):

    try:

        # Check whether a document has been uploaded.
        document_count = (

            db.query(
                func.count(models.DocumentChunk.id)
            )

            .scalar()
        )

        if not document_count:

            raise HTTPException(
                status_code=400,
                detail="Upload a document before asking questions."
            )

        # Find the five most relevant chunks.
        chunks = retrieve_chunks(
            db,
            request.question,
            top_k=5
        )

        if not chunks:

            raise HTTPException(
                status_code=404,
                detail="No relevant document passages were found."
            )

        # Generate an answer using the retrieved passages.
        result = generate_answer(
            request.question,
            chunks
        )

        # Map AI source references to original document locations.
        citations = build_citations(
            result["answer"],
            chunks
        )

        return {

            **result,

            "citations": citations
        }

    except HTTPException:

        raise

    except Exception:

        raise HTTPException(
            status_code=503,
            detail="The AI service is temporarily unavailable. Please try again."
        )
