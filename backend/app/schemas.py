from pydantic import BaseModel, Field


# Incoming question request.
class AskRequest(BaseModel):

    question: str = Field(
        min_length=2,
        max_length=1000
    )


# Information returned for each citation.
class Citation(BaseModel):

    reference: str

    filename: str

    location: str

    source: str

    text: str


# Response returned by the question endpoint.
class AskResponse(BaseModel):

    answer: str

    citations: list[Citation]

    latency_ms: float

    prompt_tokens: int | None

    response_tokens: int | None

    total_tokens: int | None
