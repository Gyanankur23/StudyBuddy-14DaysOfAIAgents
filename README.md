# StudyBuddy:- 14 Days AI Agents Challenge with Indian Data Club and CodeBasics

[![Python](https://img.shields.io/badge/python-3.14-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/UI-streamlit-red?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/framework-langchain-green)](https://www.langchain.com/)
[![ChromaDB](https://img.shields.io/badge/vector%20store-chromadb-orange)](https://www.trychroma.com/)
[![n8n](https://img.shields.io/badge/automation-n8n-ff6d5a)](https://n8n.io/)

An end-to-end study assistant built for the **14 Days of AI Agents** challenge.
It combines LangChain chains, Pydantic-validated structured outputs, chat
memory, a local Chroma knowledge base, grounded RAG over your own notes, and
importable n8n workflows — including an agent backed by NVIDIA NIM and Qdrant.

**Keywords:** AI agents, LangChain, RAG, retrieval-augmented generation,
Streamlit, ChromaDB, vector embeddings, structured output, Pydantic, chat
memory, NVIDIA NIM, Qdrant, n8n workflows, Gemini API, LLM applications,
14 Days of AI Agents, Indian Data Club, Codebasics.

## Features

| Mode | What it does |
|------|--------------|
| Chat | Conversational tutor with trimmed history and a check-understanding persona |
| Explain | Clear topic explanations, optionally followed by parallel revision bullets |
| Flashcards | Structured flashcard decks rendered in expanders |
| Quiz | Multiple-choice quizzes with schema-validated answers and instant grading |
| Summarise my notes | Stuff or map-reduce summarisation of files in `data/` |
| Ask my notes | RAG Q&A grounded in retrieved chunks, with `[source p.X]` citations and a Sources panel |

## Architecture

```
app.py (Streamlit UI)
  |
  +-- studybuddy/
  |     +-- llm.py        provider factory: get_llm() -> Gemini / Groq / Ollama
  |     +-- chains.py     explain, study, flashcards, quiz, summarise chains
  |     +-- schemas.py    Pydantic v2 models for structured LLM output
  |     +-- chat.py       persona prompt + history trimming
  |     +-- loaders.py    PDF / TXT / Markdown loaders with source+page metadata
  |     +-- kb.py         chunking, embeddings, persistent Chroma index
  |     +-- rag.py        grounded retrieval chain with citations
  |
  +-- data/               study notes consumed by loaders and RAG
  +-- daily/              day-by-day challenge logs and LinkedIn drafts
  +-- n8n/                importable workflow JSONs (Days 12-14)
```

## Quick start

### 1. Install

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
# source .venv/bin/activate

pip install -r requirements.txt
```

Requires **Python 3.14+** (versions are pinned to a tested, compatible set).

### 2. Configure

```bash
copy .env.example .env      # Windows
# cp .env.example .env      # macOS / Linux
```

Edit `.env`:

```dotenv
LLM_PROVIDER=gemini
GOOGLE_API_KEY=your-key-here
```

Get a Gemini key at <https://aistudio.google.com/apikey>. `LLM_PROVIDER`
also accepts `groq` or `ollama` if you add the corresponding keys/models —
see `.env.example` for the variable names.

### 3. Run

```bash
streamlit run app.py
```

Open <http://localhost:8501>. The first visit to **Ask my notes** builds the
Chroma index automatically (~10 s for the bundled sample notes). Afterwards,
adding or editing files in `data/` triggers a rebuild on the next query — no
manual step required.

## Packages

All dependencies are pinned in `requirements.txt` and verified on
**Python 3.14**:

| Package | Purpose |
|---------|---------|
| `streamlit` | Web UI framework for the StudyBuddy app |
| `langchain-core` | LCEL primitives: prompts, messages, output parsers, documents |
| `langchain-google-genai` | `ChatGoogleGenerativeAI` — default Gemini provider |
| `langchain-groq` | `ChatGroq` — optional Groq provider |
| `langchain-ollama` | `ChatOllama` — optional local Ollama provider |
| `langchain-text-splitters` | `RecursiveCharacterTextSplitter` for chunking |
| `langchain-huggingface` | `HuggingFaceEmbeddings` wrapper |
| `langchain-chroma` | Chroma vector-store integration |
| `chromadb` | Embedded persistent vector database |
| `sentence-transformers` | `all-MiniLM-L6-v2` local embedding model |
| `torch` | Backend required by sentence-transformers |
| `pypdf` | PDF text extraction for `loaders.py` |
| `pydantic` | v2 schemas for structured LLM outputs |
| `python-dotenv` | `.env` loading |

## Deploy to Streamlit Community Cloud

1. Push this repo to GitHub (already done).
2. Go to <https://share.streamlit.io> and sign in with GitHub.
3. Click **Create app** → select `Gyanankur23/StudyBuddy-14DaysOfAIAgents`,
   branch `main`, main file `app.py`.
4. In **Advanced settings**, add the secret:
   `GOOGLE_API_KEY` = your Gemini key.
5. Click **Deploy**. First deploy installs `requirements.txt` (~5–10 min).

Notes for Cloud deploys:

- The app writes `chroma_db/` at runtime. Community Cloud containers are
  ephemeral — the index rebuilds on first **Ask my notes** use (~15 s for
  the bundled notes). To persist it, you can later move to an external
  vector store or accept the rebuild cost.
- Only `data/` sample files ship in the repo; add your own notes by
  committing them to `data/`.

## Project structure

```
studybuddy-14days/
├── app.py                  Streamlit application
├── requirements.txt        pinned dependencies
├── .env.example            environment variable template (no secrets)
├── .gitignore              excludes .env, venv, chroma_db, caches
├── studybuddy/
│   ├── __init__.py
│   ├── llm.py              get_llm() provider factory
│   ├── chains.py           LCEL chains for all study features
│   ├── schemas.py          Pydantic v2 Flashcard/Quiz models
│   ├── chat.py             chat() with persona and history trimming
│   ├── loaders.py          load_all() for PDF/TXT/MD with metadata
│   ├── kb.py               split_docs, embeddings, build_index, retriever
│   └── rag.py              rag_chain with citations and fallback
├── data/                   sample public study notes
├── daily/                  day01.md - day14.md challenge logs
└── n8n/                    workflow JSONs + README for Days 12-14
```

## Design decisions

- **Provider-agnostic LLM.** All model access goes through `get_llm()`;
  switching providers is an `.env` change, not a code change.
- **Structured outputs over prompt parsing.** Flashcards and quizzes are
  Pydantic models passed to `with_structured_output`, so invalid model output
  fails validation instead of corrupting the UI.
- **Parallel generation.** `study_chain` issues three revision prompts via
  `.batch()` rather than sequential calls.
- **Trimmed memory.** Chat history is capped to the system prompt plus the
  most recent turns (`CHAT_RECENT_TURNS`, default 6) to bound cost and latency.
- **Idempotent, self-healing index.** `chroma_db/` persists between runs;
  a manifest of `data/` file fingerprints triggers automatic rebuilds when
  sources change.
- **Grounded answers only.** The RAG prompt requires `[source p.X]` citations
  and an exact fallback string when context is missing.

## n8n workflows (Days 12-14)

Importable, credential-free workflow skeletons live in `n8n/`:

| File | Purpose |
|------|---------|
| `day12-intro-workflow.json` | Manual Trigger -> Wikipedia summary -> LLM chain |
| `day13-studybuddy-agent.json` | Chat Trigger -> AI Agent with tools and memory |
| `day14-rag-ingest.json` | Form PDF upload -> chunking -> Qdrant insert |
| `day14-rag-agent-nim.json` | Chat Trigger -> agent on NVIDIA NIM + Qdrant retrieve |

Import via **Workflows -> Import from File**, then attach credentials in the
n8n UI (NIM uses the OpenAI-compatible endpoint
`https://integrate.api.nvidia.com/v1`). Full instructions and a secret-scan
command are in [`n8n/README.md`](n8n/README.md).

## Milestones

| Tag | Scope |
|-----|-------|
| `v0.1` | Days 1-7: LLM factory, schemas, chains, chat memory, Streamlit UI |
| `v0.2` | Days 8-11: loaders, chunking, embeddings, Chroma index, RAG, summarisation |
| `v1.0` | Days 12-14: n8n workflows including NVIDIA NIM + Qdrant agent |

## Security

- `.env`, `.venv/`, `chroma_db/`, and caches are gitignored — never commit
  keys or local data.
- `.env.example` contains variable names only.
- All n8n JSONs are credential-free; credentials are attached inside n8n.
- Dependencies are pinned to versions verified on Python 3.14. Note:
  `langchain-community` has been sunset — this project uses the standalone
  `langchain-*` packages instead.

## Daily logs

`daily/day01.md` through `daily/day14.md` document each day's concept,
challenge notes (model comparisons, retrieval tuning, grounding checks), and
a LinkedIn post draft.
