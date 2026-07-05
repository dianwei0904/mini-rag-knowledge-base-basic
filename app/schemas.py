from pydantic import BaseModel, Field, field_validator


class AskRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=300,
        description="The user's question.",
    )

    @field_validator("question")
    @classmethod
    def question_must_not_be_blank(cls, value: str) -> str:
        cleaned_value = value.strip()

        if not cleaned_value:
            raise ValueError("question must not be blank")

        return cleaned_value


class Document(BaseModel):
    source: str
    title: str
    content: str


class Chunk(BaseModel):
    chunk_id: str
    source: str
    title: str
    content: str


class RetrievedChunk(BaseModel):
    chunk_id: str
    source: str
    title: str
    content: str
    score: int


class AskResponse(BaseModel):
    question: str
    matched_context_count: int
    context: list[RetrievedChunk]
    assembled_context: str
    answer: str
    trace: dict[str, str]


class DocumentsResponse(BaseModel):
    document_count: int
    documents: list[Document]


class ChunksResponse(BaseModel):
    chunk_count: int
    chunks: list[Chunk]