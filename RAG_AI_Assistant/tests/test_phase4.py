
from app.generation.rag_chain import rag_chain

question = "What is Retrieval Augmented Generation?"

result = rag_chain.generate_answer(question)

print("\nQUESTION:")
print(question)

print("\nGENERATED ANSWER:")
print(result["answer"])

print("\nDOCUMENT SOURCES:")
for source in result["sources"]:
    print(source)

assert result["answer"].strip()

print("\nPHASE 4 TEST COMPLETED!")
