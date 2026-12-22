"""LLM factory: pick a provider via LLM_PROVIDER in .env.

Supported providers:
    gemini  (default) - Google Gemini via langchain-google-genai
    groq             - Groq via langchain-groq
    ollama           - local Ollama via langchain-ollama
"""

import os

from dotenv import load_dotenv

load_dotenv()

DEFAULT_MODEL = {
    "groq": "llama-3.3-70b-versatile",
    "ollama": os.getenv("OLLAMA_MODEL", "llama3.1"),
    "gemini": "gemini-3.5-flash-lite",
}


def get_llm(provider: str | None = None, temperature: float = 0.7):
    """Return a LangChain chat model for the configured provider."""
    provider = (provider or os.getenv("LLM_PROVIDER", "gemini")).lower()

    if provider == "groq":
        from langchain_groq import ChatGroq

        return ChatGroq(
            model=os.getenv("GROQ_MODEL", DEFAULT_MODEL["groq"]),
            temperature=temperature,
        )

    if provider == "ollama":
        from langchain_ollama import ChatOllama

        return ChatOllama(
            model=DEFAULT_MODEL["ollama"],
            temperature=temperature,
        )

    if provider == "gemini":
        from langchain_google_genai import ChatGoogleGenerativeAI

        return ChatGoogleGenerativeAI(
            model=DEFAULT_MODEL["gemini"],
            temperature=temperature,
        )

    raise ValueError(f"Unknown LLM_PROVIDER: {provider!r}. Use groq, ollama, or gemini.")
