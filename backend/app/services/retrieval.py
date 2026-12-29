from app.models import DocumentChunk

from app.services.embeddings import generate_embedding


def retrieve_chunks(db, question: str, top_k=5):

    # Convert the user's question into an embedding.
    question_embedding = generate_embedding(
        question,
        "RETRIEVAL_QUERY"
    )

    # Find the closest document embeddings.
    results = (

        db.query(DocumentChunk)

        .order_by(
            DocumentChunk.embedding.cosine_distance(
                question_embedding
            )
        )

        .limit(top_k)

        .all()
    )

    return results
