
from app.core.config import settings
from app.vectorstore.chroma_store import vector_store
from app.embeddings.embedding_model import embedding_model


class DocumentRetriever:

    def __init__(self):
        self.vector_store = vector_store

    def search(self, query: str, top_k: int = None) -> list[dict]:

        if not query or not query.strip():
            raise ValueError("Search query cannot be empty.")

        if self.vector_store.get_document_count() == 0:
            return []

        top_k = top_k or settings.TOP_K

        query_embedding = (
            embedding_model.generate_query_embedding(query)
        )

        results = self.vector_store.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(
                top_k,
                self.vector_store.get_document_count()
            ),
            include=["documents", "metadatas", "distances"]
        )

        retrieved_documents = []

        for index, text in enumerate(results["documents"][0]):

            distance = results["distances"][0][index]
            metadata = results["metadatas"][0][index]

            retrieved_documents.append({
                "text": text,
                "source": metadata.get("source"),
                "page": metadata.get("page"),
                "chunk_id": metadata.get("chunk_id"),
                "distance": distance,
                "similarity": 1 - distance
            })

        return retrieved_documents

