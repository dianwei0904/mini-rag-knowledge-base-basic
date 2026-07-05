from pathlib import Path

from app.schemas import Document


KNOWLEDGE_BASE_DIR = Path(__file__).resolve().parent.parent / "knowledge_base"


def load_documents() -> list[Document]:
    documents: list[Document] = []

    for file_path in sorted(KNOWLEDGE_BASE_DIR.glob("*.md")):
        content = file_path.read_text(encoding="utf-8").strip()

        if not content:
            continue

        title = extract_title(content=content, fallback=file_path.stem)

        documents.append(
            Document(
                source=file_path.name,
                title=title,
                content=content,
            )
        )

    return documents


def extract_title(content: str, fallback: str) -> str:
    for line in content.splitlines():
        cleaned_line = line.strip()

        if cleaned_line.startswith("# "):
            return cleaned_line.replace("# ", "", 1).strip()

    return fallback