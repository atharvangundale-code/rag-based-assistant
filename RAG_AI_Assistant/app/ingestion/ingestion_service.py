
from pathlib import Path

from app.ingestion.document_loader import load_document
from app.ingestion.text_splitter import process_documents
from app.vectorstore.chroma_store import vector_store


def ingest_document(file_path: str) -> dict:
    path = Path(file_path)

    documents = load_document(str(path))
    chunks = process_documents(documents)

    stored_count = vector_store.add_documents(chunks)

    return {
        "filename": path.name,
        "pages_or_sections": len(documents),
        "chunks_created": len(chunks),
        "chunks_stored": stored_count,
        "status": "success"
    }
