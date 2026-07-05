from app.schemas import Chunk, RetrievedChunk


KEYWORD_ALIASES = {
    "fastapi": ["fastapi", "api", "服務入口", "協調層"],
    "rag": ["rag", "retrieval", "augmentation", "generation", "知識庫"],
    "檢索": ["檢索", "搜尋", "retrieval", "retriever"],
    "切片": ["切片", "chunk", "chunking", "段落"],
    "context": ["context", "上下文", "資料"],
    "qa": ["qa", "測試", "邊界", "驗證"],
    "資料不足": ["資料不足", "不知道", "找不到", "不足"],
}


def retrieve_relevant_chunks(
    question: str,
    chunks: list[Chunk],
    top_k: int = 3,
) -> list[RetrievedChunk]:
    scored_chunks: list[RetrievedChunk] = []

    for chunk in chunks:
        score = calculate_score(question=question, chunk=chunk)

        if score > 0:
            scored_chunks.append(
                RetrievedChunk(
                    chunk_id=chunk.chunk_id,
                    source=chunk.source,
                    title=chunk.title,
                    content=chunk.content,
                    score=score,
                )
            )

    scored_chunks.sort(
        key=lambda retrieved_chunk: retrieved_chunk.score,
        reverse=True,
    )

    return scored_chunks[:top_k]


def calculate_score(question: str, chunk: Chunk) -> int:
    normalized_question = question.lower()
    normalized_content = f"{chunk.title} {chunk.content}".lower()

    score = 0

    for keyword, aliases in KEYWORD_ALIASES.items():
        keyword_matched_in_question = keyword.lower() in normalized_question
        alias_matched_in_question = any(
            alias.lower() in normalized_question
            for alias in aliases
        )

        if not keyword_matched_in_question and not alias_matched_in_question:
            continue

        for alias in aliases:
            if alias.lower() in normalized_content:
                score += 1

    return score