# Day 11 — Grounding & Citations (RAG complete)

## Concept
A RAG answer is only trustworthy if it's grounded. The prompt forces the
model to use ONLY retrieved context, cite every fact as `[source p.X]`, and
return a fixed fallback — "I don't know from these notes." — when the context
doesn't contain the answer. Saying "I don't know" is a feature.

## What I built
- `studybuddy/rag.py`: `rag_chain(question)` returns `{answer, sources}`
- `_format_context` prepends `[source p.X]` headers to each chunk
- `app.py` "Ask my notes" mode builds the index on demand and shows a Sources
  expander with the actual retrieved passages
- `rag_chain` returns the source Documents so the UI can show its work

## Challenge notes
- The fallback string must be exact and distinctive so you can grep logs for
  it — it means retrieval or coverage failed, not that the model is dumb.
- Showing sources in the UI is the cheapest trust-builder you can ship.
- Tag `v0.2` here: days 8–11 deliver the full RAG pipeline.

## LinkedIn draft
Day 11: grounded RAG — the model must cite [source p.X] for every fact and
say "I don't know from these notes" when context is missing. The Sources
expander in the UI shows exactly what was retrieved. v0.2 tagged.
```
