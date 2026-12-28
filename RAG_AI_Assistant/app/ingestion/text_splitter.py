
from app.core.config import settings


def split_text(
    text: str,
    chunk_size: int = None,
    chunk_overlap: int = None
) -> list[str]:

    chunk_size = chunk_size or settings.CHUNK_SIZE
    chunk_overlap = (
        chunk_overlap
        if chunk_overlap is not None
        else settings.CHUNK_OVERLAP
    )

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("Invalid chunk overlap.")

    words = text.split()

    if not words:
        return []

    chunks = []
    start = 0

    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunks.append(" ".join(words[start:end]))

        if end == len(words):
            break

        start = end - chunk_overlap

    return chunks


def process_documents(documents: list[dict]) -> list[dict]:

    processed_chunks = []

    for document in documents:
        text_chunks = split_text(document["text"])

        for index, chunk in enumerate(text_chunks):
            processed_chunks.append({
                "text": chunk,
                "source": document["source"],
                "page": document.get("page"),
                "chunk_id": index
            })

    return processed_chunks
