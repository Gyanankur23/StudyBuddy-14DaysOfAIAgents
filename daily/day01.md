# Day 1 — Setup & First LLM Call

## Concept
Everything starts with a single LLM call. A chat model is just a function:
messages in, text out. Wrapping it in LangChain gives us chains, structured
output, and provider swapping for free.

## What I built
- Repo skeleton: `studybuddy/` package, `app.py`, `data/`, `daily/`, `n8n/`
- `.env.example` with key names only; `.gitignore` covers `.env`, `chroma_db/`,
  `.venv/`
- `requirements.txt` pinned to compatible versions — notably the standalone
  `langchain-*` packages, since `langchain-community` has been sunset

## Notes
- Pin versions at install time and re-verify after upgrades; LangChain moves
  fast and APIs like `with_structured_output` shift between minor releases.

## LinkedIn draft
Day 1 of #14DaysOfAI Agents done: repo skeleton, pinned deps, and a clean
.env policy. The boring setup day is what makes the agent days actually work.
```
