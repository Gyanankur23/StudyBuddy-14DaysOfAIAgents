# Day 8 — Document Loaders & Summarisation

## Concept
RAG starts with ingestion. `load_all("data")` walks a folder, reads PDFs via
pypdf and text files directly, and stamps every `Document` with `source` and
`page` metadata — that metadata is what powers citations later.

## What I built
- `studybuddy/loaders.py`: `load_all(folder)` supporting `.pdf`, `.txt`, `.md`
- `summarise_chain(docs, mode="stuff"|"map-reduce")`
  - **stuff**: concatenate all docs into one prompt — fine for small note sets
  - **map-reduce**: summarise each doc, then combine partial summaries —
    scales to larger corpora without blowing the context window

## Challenge notes
- Stuff is cheaper and preserves cross-document connections; map-reduce loses
  some global coherence but never overflows context. Pick by corpus size.
- Keep the per-document source header (`--- file p.X ---`) in the prompt so
  the summary can attribute facts.

## LinkedIn draft
Day 8: loaders with source/page metadata + two summarisation strategies —
stuff for small note dumps, map-reduce for bigger corpora. The metadata you
attach at load time is what makes citations possible in RAG later.
```
