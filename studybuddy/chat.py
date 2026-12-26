"""Chat with memory: persona + history trimming."""

import os

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from .llm import get_llm

SYSTEM_PROMPT = (
    "You are StudyBuddy, a friendly and encouraging study assistant. "
    "Explain concepts simply, celebrate progress, and always end your reply "
    "with one short check-your-understanding question."
)

RECENT_TURNS = int(os.getenv("CHAT_RECENT_TURNS", "6"))

_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        MessagesPlaceholder("history"),
        ("human", "{user_text}"),
    ]
)


def trim_history(history: list, recent_turns: int = RECENT_TURNS) -> list:
    """Keep only the most recent `recent_turns` messages (one turn = 2 msgs)."""
    return history[-(recent_turns * 2) :]


def _to_text(message) -> str:
    """Normalise AIMessage.content (str or list of content blocks) to text."""
    content = getattr(message, "content", message)
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in content
        )
    return str(content)


def chat(history: list, user_text: str, provider: str | None = None) -> str:
    """Reply to `user_text` given `history` (list of BaseMessage or tuples).

    Returns the assistant's reply text. Caller is responsible for appending
    the new Human/AI messages to history.
    """
    trimmed = trim_history(history)
    llm = get_llm(provider)
    chain = _prompt | llm
    response = chain.invoke({"history": trimmed, "user_text": user_text})
    return _to_text(response)
