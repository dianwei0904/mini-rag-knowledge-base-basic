from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_check_should_return_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "mini-rag-knowledge-base-basic",
    }


def test_documents_should_be_loaded() -> None:
    response = client.get("/documents")
    data = response.json()

    assert response.status_code == 200
    assert data["document_count"] == 3
    assert len(data["documents"]) == 3


def test_chunks_should_be_created_from_documents() -> None:
    response = client.get("/chunks")
    data = response.json()

    assert response.status_code == 200
    assert data["chunk_count"] > 3
    assert len(data["chunks"]) == data["chunk_count"]


def test_ask_rag_question_should_return_relevant_context() -> None:
    response = client.post(
        "/ask",
        json={
            "question": "RAG 的 Retrieval 和 Context Assembly 是什麼？"
        },
    )
    data = response.json()

    assert response.status_code == 200
    assert data["matched_context_count"] >= 1
    assert "RAG" in data["answer"] or "檢索" in data["answer"]
    assert "rag_basics.md" in data["assembled_context"]
    assert data["trace"]["retrieve_context"].startswith("matched")


def test_ask_fastapi_question_should_return_ai_engineering_context() -> None:
    response = client.post(
        "/ask",
        json={
            "question": "FastAPI 在 AI 應用中負責什麼？"
        },
    )
    data = response.json()

    assert response.status_code == 200
    assert data["matched_context_count"] >= 1
    assert "FastAPI" in data["answer"]
    assert "ai_engineering.md" in data["assembled_context"]


def test_ask_chunking_question_should_return_chunking_context() -> None:
    response = client.post(
        "/ask",
        json={
            "question": "文件切片 chunking 是什麼？"
        },
    )
    data = response.json()

    assert response.status_code == 200
    assert data["matched_context_count"] >= 1
    assert "chunking.md" in data["assembled_context"]


def test_unknown_question_should_return_insufficient_context() -> None:
    response = client.post(
        "/ask",
        json={
            "question": "今天晚餐適合吃什麼？"
        },
    )
    data = response.json()

    assert response.status_code == 200
    assert data["matched_context_count"] == 0
    assert "資料不足" in data["answer"]


def test_blank_question_should_return_validation_error() -> None:
    response = client.post(
        "/ask",
        json={
            "question": "   "
        },
    )

    assert response.status_code == 422