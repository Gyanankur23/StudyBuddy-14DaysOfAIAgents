# Day 14 — RAG in n8n with NVIDIA NIM + Qdrant

## Concept
Two workflows close the loop. The ingest workflow chunks uploaded PDFs
(Recursive Character Text Splitter, 1000/200) and writes vectors to Qdrant.
The agent workflow retrieves from Qdrant as a tool and answers through an
NVIDIA NIM-hosted model — a hosted version of the same RAG pattern as
days 8–11.

## What I built
- `n8n/day14-rag-ingest.json` — Form Trigger (PDF upload) → text extraction →
  Recursive Character Text Splitter (1000/200) → Qdrant Insert Documents
- `n8n/day14-rag-agent-nim.json` — Chat Trigger → AI Agent → NIM endpoint
  `https://integrate.api.nvidia.com/v1` + Qdrant Retrieve Documents tool +
  Simple Memory; system prompt enforces the exact fallback
  "I could not find this in your study notes."

## Challenge notes
- NIM uses an OpenAI-compatible endpoint — in n8n pick the OpenAI Chat Model
  node and override the Base URL; the `nvapi-` key goes in n8n credentials,
  never in the JSON.
- Qdrant Cloud needs `QDRANT_URL` + `QDRant API key` in n8n credentials; the
  collection name must match between ingest and retrieve workflows.
- Same lesson as day 11: the strict fallback string is what separates "no
  answer in notes" from a hallucination.

## LinkedIn draft
Day 14: full-circle RAG in n8n — PDF upload → 1000/200 chunking → Qdrant,
then an agent on NVIDIA NIM that retrieves as a tool and refuses to answer
without sources. 14 days of agents: from get_llm() to a hosted RAG agent.
#14DaysOfAI Agents done.
```
