
from app.generation.llm_client import ollama_client
from app.retrieval.retriever import DocumentRetriever


class RAGChain:

    def __init__(self):
        self.retriever = DocumentRetriever()

    def generate_answer(
        self,
        question: str,
        chat_history: list = None
    ) -> dict:

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        chat_history = chat_history or []

        # Keep the most recent conversation messages
        recent_history = chat_history[-6:]

        history_text = ""

        for message in recent_history:
            role = message.get("role", "unknown").upper()
            content = message.get("content", "")
            history_text += f"{role}: {content}\n"

        # Include recent context when retrieving follow-up questions
        retrieval_query = question

        if history_text:
            retrieval_query = (
                f"Previous conversation:\n{history_text}\n"
                f"Current question: {question}"
            )

        # Retrieve relevant document chunks
        retrieved_docs = self.retriever.search(retrieval_query)

        if not retrieved_docs:
            return {
                "answer": (
                    "I could not find relevant information "
                    "in the uploaded documents."
                ),
                "sources": []
            }

        context_parts = []
        sources = []

        for doc in retrieved_docs:

            source = doc.get("source", "Unknown")
            page = doc.get("page")

            location = source

            if page is not None:
                location += f", Page {page}"

            context_parts.append(
                f"Source: {location}\n"
                f"Content: {doc['text']}"
            )

            source_info = {
                "source": source,
                "page": page
            }

            if source_info not in sources:
                sources.append(source_info)

        context = "\n\n".join(context_parts)

        # Build the final RAG prompt
        prompt = f"""
You are NEXUS AI, a helpful AI document assistant.

Your task is to answer questions using ONLY the provided document context.

CONVERSATION HISTORY:
{history_text}

DOCUMENT CONTEXT:
{context}

CURRENT USER QUESTION:
{question}

STRICT RULES:
1. Use only the document context for factual answers.
2. Use conversation history to understand follow-up questions.
3. Never invent facts or information.
4. If the answer is not in the document context,
   clearly say that the information was not found.
5. Give clear and understandable answers.
6. Do not confuse similar abbreviations.
7. Do not treat previous assistant answers as verified document facts.

ANSWER:
"""

        answer = ollama_client.generate(prompt)

        return {
            "answer": answer,
            "sources": sources
        }


rag_chain = RAGChain()
