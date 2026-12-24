"""LangChain chains for the StudyBuddy app.

explain_chain  - plain explanation of a topic
study_chain    - explanation + 3 revision bullets (via .batch())
make_flashcards / make_quiz - structured outputs via with_structured_output
summarise_chain - stuff / map-reduce summarisation helpers
"""

from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate

from .llm import get_llm
from .schemas import FlashcardSet, QuizSet

EXPLAIN_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are StudyBuddy, a patient tutor. Explain the topic clearly "
            "for a student, using short paragraphs and one concrete example.",
        ),
        ("human", "Explain: {topic}"),
    ]
)

REVISION_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are StudyBuddy. Given an explanation, produce exactly 3 "
            "concise revision bullets a student should memorise.",
        ),
        ("human", "Explanation:\n{explanation}\n\nTopic: {topic}"),
    ]
)

FLASHCARD_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are StudyBuddy. Create study flashcards for the topic. "
            "Each card has a question on the front and a short answer on the back.",
        ),
        ("human", "Topic: {topic}"),
    ]
)

QUIZ_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are StudyBuddy. Create a short multiple-choice quiz. Each "
            "question has exactly 4 options and the index (0-3) of the correct one.",
        ),
        ("human", "Topic: {topic}"),
    ]
)

SUMMARISE_STUFF_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are StudyBuddy. Summarise the study notes below in bullet "
            "points, keeping key definitions and facts.",
        ),
        ("human", "{text}"),
    ]
)

SUMMARISE_MAP_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are StudyBuddy. Summarise this chunk of study notes, "
            "preserving definitions, formulas, and key facts.",
        ),
        ("human", "{text}"),
    ]
)

SUMMARISE_REDUCE_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are StudyBuddy. Combine these partial summaries into one "
            "coherent set of bullet points.",
        ),
        ("human", "{text}"),
    ]
)


def explain_chain(topic: str, provider: str | None = None) -> str:
    llm = get_llm(provider)
    return (EXPLAIN_PROMPT | llm | StrOutputParser()).invoke({"topic": topic})


def study_chain(topic: str, provider: str | None = None) -> dict:
    """Explain a topic, then generate 3 revision bullets in parallel."""
    llm = get_llm(provider)
    explanation = (EXPLAIN_PROMPT | llm | StrOutputParser()).invoke({"topic": topic})

    revise_chain = REVISION_PROMPT | llm | StrOutputParser()
    bullets = revise_chain.batch(
        [{"explanation": explanation, "topic": topic} for _ in range(3)]
    )
    flat = [line.strip("- ").strip() for b in bullets for line in b.splitlines() if line.strip()]
    return {"explanation": explanation, "revision_bullets": flat[:3] or bullets}


def make_flashcards(topic: str, provider: str | None = None) -> FlashcardSet:
    llm = get_llm(provider)
    structured = llm.with_structured_output(FlashcardSet)
    return (FLASHCARD_PROMPT | structured).invoke({"topic": topic})


def make_quiz(topic: str, provider: str | None = None) -> QuizSet:
    llm = get_llm(provider)
    structured = llm.with_structured_output(QuizSet)
    return (QUIZ_PROMPT | structured).invoke({"topic": topic})


def summarise_chain(
    docs: list[Document],
    mode: str = "stuff",
    provider: str | None = None,
) -> str:
    """Summarise documents.

    mode="stuff": concatenate everything into one prompt (small note sets).
    mode="map-reduce": summarise each chunk, then combine the summaries.
    """
    llm = get_llm(provider)
    parser = StrOutputParser()

    if mode == "map-reduce":
        map_chain = SUMMARISE_MAP_PROMPT | llm | parser
        partials = map_chain.batch([{"text": d.page_content} for d in docs])
        combined = "\n\n".join(partials)
        return (SUMMARISE_REDUCE_PROMPT | llm | parser).invoke({"text": combined})

    text = "\n\n".join(f"--- {d.metadata.get('source', 'notes')} ---\n{d.page_content}" for d in docs)
    return (SUMMARISE_STUFF_PROMPT | llm | parser).invoke({"text": text})
