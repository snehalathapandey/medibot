from typing import List, Dict
from .llm import LLMClient

SYSTEM_PROMPT = """You are MediBot, an intelligent healthcare assistant for MediAssist Health Network.
You answer questions based ONLY on the provided document chunks. Always cite your sources.
If the provided chunks don't contain enough information to answer, say so clearly.
Never make up information. Be precise and professional in your responses."""


def rag_chain(question: str, chunks: List[Dict], role: str) -> Dict:
    llm = LLMClient()

    context_parts = []
    for i, chunk in enumerate(chunks):
        source = chunk.get("source_document", "Unknown")
        section = chunk.get("section_title", "Untitled")
        collection = chunk.get("collection", "general")
        context_parts.append(
            f"[Source {i+1}: {source} | Section: {section} | Collection: {collection}]\n{chunk['text']}"
        )

    context = "\n\n---\n\n".join(context_parts)

    prompt = f"""Based on the following document excerpts, answer the user's question.
Always reference specific sources when citing information.

 DOCUMENT EXCERPTS:
{context}

 USER QUESTION: {question}

 Provide a clear, accurate answer with source citations. Format your response naturally."""

    answer = llm.generate(prompt, SYSTEM_PROMPT)

    sources = []
    for chunk in chunks:
        sources.append({
            "source_document": chunk.get("source_document", "Unknown"),
            "section_title": chunk.get("section_title", "Untitled"),
            "collection": chunk.get("collection", "general"),
        })

    return {
        "answer": answer,
        "sources": sources,
        "retrieval_type": "hybrid_rag",
    }
