from app.chunker import chunk_documents
from app.document_loader import load_documents
from app.retriever import retrieve_relevant_chunks
from app.schemas import AskRequest, AskResponse, RetrievedChunk


def answer_question(request: AskRequest) -> AskResponse:
    documents = load_documents()
    chunks = chunk_documents(documents)
    retrieved_chunks = retrieve_relevant_chunks(
        question=request.question,
        chunks=chunks,
        top_k=3,
    )
    assembled_context = assemble_context(retrieved_chunks)
    answer = generate_answer(
        question=request.question,
        retrieved_chunks=retrieved_chunks,
    )

    return AskResponse(
        question=request.question,
        matched_context_count=len(retrieved_chunks),
        context=retrieved_chunks,
        assembled_context=assembled_context,
        answer=answer,
        trace={
            "load_documents": f"loaded {len(documents)} document(s)",
            "chunk_documents": f"created {len(chunks)} chunk(s)",
            "retrieve_context": f"matched {len(retrieved_chunks)} chunk(s)",
            "assemble_context": "assembled retrieved chunks into context",
            "generate_answer": "generated deterministic answer without external LLM",
        },
    )


def assemble_context(retrieved_chunks: list[RetrievedChunk]) -> str:
    if not retrieved_chunks:
        return "目前沒有找到可用的 context。"

    context_blocks = []

    for index, chunk in enumerate(retrieved_chunks, start=1):
        context_blocks.append(
            f"[Context {index}]\n"
            f"Source: {chunk.source}\n"
            f"Title: {chunk.title}\n"
            f"Score: {chunk.score}\n"
            f"Content: {chunk.content}"
        )

    return "\n\n".join(context_blocks)


def generate_answer(
    question: str,
    retrieved_chunks: list[RetrievedChunk],
) -> str:
    if not retrieved_chunks:
        return (
            "目前知識庫沒有足夠資料可以回答這個問題。"
            "在 RAG 系統中，這種情況應該回報資料不足，而不是硬掰答案。"
        )

    source_list = ", ".join(
        sorted({chunk.source for chunk in retrieved_chunks})
    )

    summarized_context = " ".join(
        chunk.content
        for chunk in retrieved_chunks
    )

    return (
        f"根據目前檢索到的知識庫內容，問題「{question}」可以這樣理解："
        f"{summarized_context}"
        f" 以上回答主要依據來源：{source_list}。"
    )