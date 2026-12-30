# Day 10 — Retrieval: k, Similarity & MMR

## Concept
`get_retriever(search_type=..., k=...)` wraps Chroma's similarity search.
`k` controls how many chunks enter the prompt — too few misses context, too
many dilutes it and costs tokens. MMR (Maximal Marginal Relevance) re-ranks
to trade a little similarity for diversity, avoiding near-duplicate chunks.

## What I built
- `get_retriever(persist_dir, search_type="similarity", k=4)`
- `rag_chain(question, k=4, search_type="similarity")` passes both through
- Default `k=4`: enough context for most note questions, small enough to
  keep prompts cheap

## Challenge notes
- Rule of thumb: raise `k` for broad questions, lower it for specific facts.
- MMR helps when your corpus has repetitive content (e.g., slides with the
  same header on every page).
- Always inspect retrieved chunks during debugging — retrieval failures look
  identical to model failures from the outside.

## LinkedIn draft
Day 10: retrieval tuning — k=4 chunks by default, similarity vs MMR for
diversity. Most "the AI gave a wrong answer" bugs are actually retrieval
bugs. Check what got retrieved before blaming the model.
```
