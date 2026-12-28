
from app.ingestion.ingestion_service import ingest_document
from app.retrieval.retriever import DocumentRetriever
from pathlib import Path

sample_file = Path("data/uploads/sample.txt")

sample_file.parent.mkdir(parents=True, exist_ok=True)

sample_file.write_text(
    """
    Retrieval Augmented Generation combines information
    retrieval with generative AI. It allows an AI assistant
    to answer questions using external documents.
    Vector embeddings represent text as numerical vectors.
    """,
    encoding="utf-8"
)

print("\n--- Testing Document Ingestion ---")

result = ingest_document(str(sample_file))
print(result)

assert result["chunks_stored"] > 0

print("\n--- Testing Semantic Retrieval ---")

retriever = DocumentRetriever()
results = retriever.search(
    "What is Retrieval Augmented Generation?"
)

for item in results:
    print("\nSource:", item["source"])
    print("Text:", item["text"])
    print("Similarity:", item["similarity"])

assert len(results) > 0

print("\nRAG RETRIEVAL TEST PASSED!")
