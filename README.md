# Mini RAG Knowledge Base Basic

A basic FastAPI Mini RAG project with document loading, chunking, keyword retrieval, context assembly, and pytest coverage.

## Project Goal

This project demonstrates the basic structure of a RAG-style knowledge base API.

It does not connect to a real LLM, embedding model, or vector database yet.  
The purpose is to make the RAG pipeline visible and testable before adding more complex AI components.

## What This Project Demonstrates

This project simulates a simplified RAG flow:

```text
User Question
↓
FastAPI API Layer
↓
Load Documents
↓
Chunk Documents
↓
Keyword Retrieval
↓
Context Assembly
↓
Deterministic Mock Answer
↓
JSON Response
```

## Why This Matters

A RAG application is not just a chatbot.

A reliable RAG system needs:

- Document loading
- Document chunking
- Retrieval logic
- Context assembly
- Insufficient-context handling
- Stable API response format
- Testable behavior
- Traceable processing flow

This project is designed to show those steps clearly.

## Tech Stack

- Python 3.12
- FastAPI
- Uvicorn
- Pytest
- HTTPX
- uv

## Project Structure

```text
mini-rag-knowledge-base-basic/
├── app/
│   ├── __init__.py
│   ├── chunker.py
│   ├── document_loader.py
│   ├── main.py
│   ├── rag_pipeline.py
│   ├── retriever.py
│   └── schemas.py
├── knowledge_base/
│   ├── ai_engineering.md
│   ├── chunking.md
│   └── rag_basics.md
├── scripts/
│   ├── check_env.sh
│   └── run_tests.sh
├── tests/
│   └── test_api.py
├── .gitignore
├── pyproject.toml
├── README.md
└── requirements.txt
```

## Setup

```bash
cd /Users/dianwei/Desktop/mini-rag-knowledge-base-basic

uv venv --python 3.12
source .venv/bin/activate

uv pip install fastapi "uvicorn[standard]" pytest httpx
uv pip freeze > requirements.txt

chmod +x scripts/check_env.sh
chmod +x scripts/run_tests.sh
```

## Check Environment

```bash
./scripts/check_env.sh
```

Expected result:

```text
環境檢查完成
```

## Run Tests

```bash
./scripts/run_tests.sh
```

Expected result:

```text
8 passed
```

## Run API Server

```bash
.venv/bin/python -m uvicorn app.main:app --reload
```

Open API docs:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### Health Check

```http
GET /health
```

Expected response:

```json
{
  "status": "ok",
  "service": "mini-rag-knowledge-base-basic"
}
```

### List Documents

```http
GET /documents
```

This endpoint shows which markdown documents were loaded from the knowledge base.

### List Chunks

```http
GET /chunks
```

This endpoint shows how documents were split into chunks.

### Ask Question

```http
POST /ask
```

Example request:

```json
{
  "question": "RAG 的 Retrieval 和 Context Assembly 是什麼？"
}
```

Example response fields:

```json
{
  "question": "RAG 的 Retrieval 和 Context Assembly 是什麼？",
  "matched_context_count": 1,
  "context": [],
  "assembled_context": "...",
  "answer": "...",
  "trace": {
    "load_documents": "...",
    "chunk_documents": "...",
    "retrieve_context": "...",
    "assemble_context": "...",
    "generate_answer": "..."
  }
}
```

## Test Scenarios

| Case | Expected Result |
|---|---|
| Health check | Return service status |
| Load documents | Return 3 markdown documents |
| Create chunks | Return chunks generated from documents |
| Ask RAG question | Return RAG-related context |
| Ask FastAPI question | Return AI engineering context |
| Ask chunking question | Return chunking context |
| Unknown topic | Return insufficient-context answer |
| Blank question | Return 422 validation error |

## AI Engineering Concept

This project maps to the basic RAG pipeline:

```text
R = Retrieval
A = Augmentation / Context Assembly
G = Generation
```

In this project:

- Retrieval is implemented with keyword matching.
- Augmentation is implemented with assembled context.
- Generation is simulated with a deterministic local answer.
- FastAPI works as the API and orchestration layer.

## Current Limitations

This project intentionally keeps the implementation simple.

It does not include:

- Real LLM API
- Embeddings
- Vector database
- File upload
- Authentication
- Production deployment

These will be added in later projects.

## Portfolio Description

Built a FastAPI-based Mini RAG Knowledge Base API with document loading, paragraph chunking, keyword retrieval, context assembly, insufficient-context handling, traceable response output, and pytest-based API coverage.