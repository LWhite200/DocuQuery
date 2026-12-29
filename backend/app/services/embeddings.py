from google import genai
from google.genai import types
from app.services.retry import retry_gemini
from app.config import settings


# Create the Gemini client.
client = genai.Client(
    api_key=settings.gemini_api_key
)


# Must match the Vector dimension in models.py.
EMBEDDING_DIMENSIONS = 768

@retry_gemini
def generate_embedding(text: str, task_type: str):

    response = client.models.embed_content(

        model=settings.embedding_model,

        contents=text,

        config=types.EmbedContentConfig(

            task_type=task_type,

            output_dimensionality=EMBEDDING_DIMENSIONS
        )
    )

    return response.embeddings[0].values
