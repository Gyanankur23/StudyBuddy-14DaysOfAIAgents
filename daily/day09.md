# Day 9 — Chunking & Embeddings

## Concept
Vector stores don't take documents, they take chunks. `RecursiveCharacterTextSplitter`
splits on paragraph → line → sentence → word boundaries so chunks stay
semantically coherent. Each chunk is embedded with
`sentence-transformers/all-MiniLM-L6-v2` — small, fast, good enough for notes.

## What I built
- `split_docs(docs, chunk_size=1000, chunk_overlap=200)`
- `get_embeddings()` → `HuggingFaceEmbeddings`
- `build_index()` → persistent Chroma at `./chroma_db`, idempotent: reuses an
  existing index unless `force=True`

## Challenge notes
- Overlap of ~20% prevents answers that straddle a chunk boundary from being
  unretrievable.
- Idempotent index builds matter for the Streamlit app — users shouldn't
  re-embed 3MB of notes on every click.
- MiniLM runs locally; no API key, no data leaves the machine.

## LinkedIn draft
Day 9: chunking strategy is where RAG quality is won or lost. Recursive
splitting at 1000/200 keeps context coherent, MiniLM embeddings run fully
local, and the Chroma index build is idempotent so the app stays fast.
```
