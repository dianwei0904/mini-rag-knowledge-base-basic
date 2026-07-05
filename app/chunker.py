from app.schemas import Chunk, Document


def chunk_documents(documents: list[Document]) -> list[Chunk]:
    chunks: list[Chunk] = []

    for document in documents:
        paragraphs = split_into_paragraphs(document.content)

        for index, paragraph in enumerate(paragraphs, start=1):
            chunk_id = f"{document.source}::chunk-{index}"

            chunks.append(
                Chunk(
                    chunk_id=chunk_id,
                    source=document.source,
                    title=document.title,
                    content=paragraph,
                )
            )

    return chunks


def split_into_paragraphs(content: str) -> list[str]:
    raw_blocks = content.split("\n\n")
    paragraphs = []

    for block in raw_blocks:
        cleaned_block = " ".join(
            line.strip()
            for line in block.splitlines()
            if line.strip()
        )

        if cleaned_block:
            paragraphs.append(cleaned_block)

    return paragraphs