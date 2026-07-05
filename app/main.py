from fastapi import FastAPI

from app.chunker import chunk_documents
from app.document_loader import load_documents
from app.rag_pipeline import answer_question
from app.schemas import AskRequest, AskResponse, ChunksResponse, DocumentsResponse


app = FastAPI(
    title="Mini RAG Knowledge Base Basic",
    description=(
        "A basic FastAPI Mini RAG project with document loading, chunking, "
        "keyword retrieval, context assembly, and pytest coverage."
    ),
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "mini-rag-knowledge-base-basic",
    }


@app.get("/documents", response_model=DocumentsResponse)
def get_documents() -> DocumentsResponse:
    documents = load_documents()

    return DocumentsResponse(
        document_count=len(documents),
        documents=documents,
    )


@app.get("/chunks", response_model=ChunksResponse)
def get_chunks() -> ChunksResponse:
    documents = load_documents()
    chunks = chunk_documents(documents)

    return ChunksResponse(
        chunk_count=len(chunks),
        chunks=chunks,
    )


@app.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest) -> AskResponse:
    return answer_question(request)