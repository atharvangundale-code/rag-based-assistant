
import uuid
import chromadb

from app.core.config import settings
from app.embeddings.embedding_model import embedding_model


class ChromaVectorStore:

    def __init__(self):
        self.client = chromadb.PersistentClient(
            path=str(settings.CHROMA_DB_PATH)
        )

        self.collection = self.client.get_or_create_collection(
            name="rag_documents",
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(self, chunks: list[dict]) -> int:

        if not chunks:
            return 0

        texts = [chunk["text"] for chunk in chunks]

        embeddings = embedding_model.generate_embeddings(texts)

        ids = [str(uuid.uuid4()) for _ in chunks]

        metadatas = []

        for chunk in chunks:
            metadata = {
                "source": str(chunk["source"]),
                "chunk_id": int(chunk["chunk_id"])
            }

            if chunk.get("page") is not None:
                metadata["page"] = int(chunk["page"])

            metadatas.append(metadata)

        self.collection.add(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas
        )

        return len(chunks)

    def get_document_count(self) -> int:
        return self.collection.count()

    def delete_by_source(self, source: str):
        results = self.collection.get(
            where={"source": source}
        )

        if results["ids"]:
            self.collection.delete(ids=results["ids"])


vector_store = ChromaVectorStore()

