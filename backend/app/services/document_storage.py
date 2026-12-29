from app.models import DocumentChunk

from app.services.embeddings import generate_embedding


def store_chunks(db, filename, source, chunks):

    # Generate all embeddings before modifying the database.
    prepared_chunks = []

    for chunk in chunks:

        embedding = generate_embedding(
            chunk["content"],
            "RETRIEVAL_DOCUMENT"
        )

        prepared_chunks.append({
            "content": chunk["content"],
            "location": chunk["location"],
            "embedding": embedding
        })

    try:

        # This project intentionally supports one active document.
        # Remove the old document's chunks.
        db.query(DocumentChunk).delete(
            synchronize_session=False
        )

        # Create a database record for each new chunk.
        for chunk in prepared_chunks:

            record = DocumentChunk(

                filename=filename,

                content=chunk["content"],

                source=source,

                source_location=chunk["location"],

                embedding=chunk["embedding"]
            )

            db.add(record)

        db.commit()

        return len(prepared_chunks)

    except Exception:

        db.rollback()

        raise
