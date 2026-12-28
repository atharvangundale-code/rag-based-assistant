
from sentence_transformers import SentenceTransformer
from app.core.config import settings


class EmbeddingModel:
    def __init__(self):
        print("Loading embedding model...")
        self.model = SentenceTransformer(
            settings.EMBEDDING_MODEL,
            device="cpu"
        )
        print("Embedding model loaded successfully!")

    def generate_embeddings(self, texts):
        if not texts:
            return []

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False
        )
        return embeddings.tolist()

    def generate_query_embedding(self, query):
        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        embedding = self.model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True
        )
        return embedding.tolist()


embedding_model = EmbeddingModel()
