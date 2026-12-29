from time import perf_counter

from google.genai import types

from app.config import settings

from app.services.embeddings import client

from app.services.retry import retry_gemini


@retry_gemini
def generate_answer(question: str, chunks):

    # Prepare the retrieved chunks as numbered sources.
    context_parts = []

    for index, chunk in enumerate(chunks, start=1):

        context_parts.append(
            f"""
SOURCE [{index}]
Location: {chunk.source_location}
Content: {chunk.content}
"""
        )

    context = "\n".join(context_parts)

    # Give Gemini the question and retrieved document context.
    prompt = f"""
You are DocuQuery, a document question-answering assistant.

Answer the question using ONLY the provided sources.

Rules:
1. Do not use outside knowledge.
2. If the sources do not contain the answer, say you could not
   find enough information in the document.
3. Cite factual claims using source labels such as [1] or [2].
4. Never invent a citation.
5. Keep the answer clear and concise.

SOURCES:
{context}

QUESTION:
{question}

ANSWER:
"""

    start_time = perf_counter()

    response = client.models.generate_content(

        model=settings.generation_model,

        contents=prompt,

        config=types.GenerateContentConfig(
            temperature=0.2
        )
    )

    # Calculate how long the generation request took.
    latency_ms = round(
        (perf_counter() - start_time) * 1000,
        2
    )

    # Retrieve token usage information.
    usage = response.usage_metadata

    return {

        "answer": response.text or "",

        "latency_ms": latency_ms,

        "prompt_tokens": (
            usage.prompt_token_count if usage else None
        ),

        "response_tokens": (
            usage.candidates_token_count if usage else None
        ),

        "total_tokens": (
            usage.total_token_count if usage else None
        )
    }
