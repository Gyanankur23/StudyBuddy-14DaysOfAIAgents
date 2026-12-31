"""Retrieval-augmented generation: answers grounded strictly in retrieved notes."""

from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from .kb import PERSIST_DIR, ensure_index, get_retriever
from .llm import get_llm

FALLBACK = "I don't know from these notes."

PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are StudyBuddy. Answer the question using ONLY the context "
            "below. Cite the source file and page like [source p.X] for every "
            "fact you use. If the context does not contain the answer, reply "
            f"exactly: {FALLBACK}",
        ),
        ("human", "Context:\n{context}\n\nQuestion: {question}"),
    ]
)


def _format_context(docs: list[Document]) -> str:
    parts = []
    for d in docs:
        src = d.metadata.get("source", "notes")
        page = d.metadata.get("page", "?")
        parts.append(f"[{src} p.{page}]\n{d.page_content}")
    return "\n\n".join(parts)


def rag_chain(
    question: str,
    provider: str | None = None,
    k: int = 4,
    search_type: str = "similarity",
) -> dict:
    """Answer `question` from the persisted knowledge base.

    Returns {"answer": str, "sources": list[Document]}.
    """
    ensure_index(PERSIST_DIR)

    retriever = get_retriever(search_type=search_type, k=k)
    docs = retriever.invoke(question)
    context = _format_context(docs)

    llm = get_llm(provider)
    answer = (PROMPT | llm | StrOutputParser()).invoke(
        {"context": context, "question": question}
    )
    return {"answer": answer, "sources": docs}
