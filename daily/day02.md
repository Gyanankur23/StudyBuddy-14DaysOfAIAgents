# Day 2 — The LLM Factory (`studybuddy/llm.py`)

## Concept
One function, `get_llm()`, returns the right chat model based on
`LLM_PROVIDER`. The rest of the codebase never imports a provider SDK
directly — swapping Groq for Gemini is a one-line `.env` change.

## What I built
- `get_llm(provider=None, temperature=0.7)`
- Providers: `gemini` (default), `groq`, `ollama`
- Sensible defaults per provider: `llama-3.3-70b-versatile` for Groq,
  `gemini-2.0-flash` for Gemini, `OLLAMA_MODEL` env var for Ollama

## Notes
- Raise a clear `ValueError` on unknown providers — fail fast at startup,
  not mid-request.
- Keep temperature as a parameter so eval-heavy features can pin it to 0.

## LinkedIn draft
Day 2: built a provider-agnostic `get_llm()`. One env var switches between
Gemini, Groq, and local Ollama — the rest of the app doesn't know the
difference. Abstraction pays off immediately.
```
