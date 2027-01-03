# n8n Workflows (Days 12–14)

Credential-free workflow skeletons for the n8n portion of the challenge.
Import via **n8n → Workflows → Import from File** (or drag-drop the JSON).

## Files

| File | Day | Purpose |
|------|-----|---------|
| `day12-intro-workflow.json` | 12 | Manual Trigger → Wikipedia HTTP → Edit Fields → Basic LLM Chain |
| `day13-studybuddy-agent.json` | 13 | Chat Trigger → AI Agent (Wikipedia + Calculator tools, Simple Memory window 5) |
| `day14-rag-ingest.json` | 14 | Form Trigger PDF upload → Recursive splitter (1000/200) → Qdrant insert |
| `day14-rag-agent-nim.json` | 14 | Chat Trigger → AI Agent on NVIDIA NIM + Qdrant retrieve-as-tool |

## Credential wiring (after import)

n8n stores credentials server-side — the JSONs contain **no keys**. After
importing, open each workflow and attach credentials to these nodes:

- **Chat Model / NIM Chat Model** — an OpenAI-compatible credential:
  - Base URL: `https://integrate.api.nvidia.com/v1` for NIM (already set in the
    node options), or your provider's URL.
  - API key: your `nvapi-...` (NVIDIA NIM) or provider key. Never paste keys
    into node parameters.
- **Qdrant nodes** — a Qdrant credential with your `QDRANT_URL` (e.g.
  `https://xxx.cloud.qdrant.io`) and `QDRANT_API_KEY`.
- Both RAG workflows must use the **same Qdrant collection** (`studybuddy`).

## Verifying no secrets

Before committing any change to these files, run:

```bash
grep -rniE "nvapi-|gsk_|AIza|api[_-]?key.*['\"][A-Za-z0-9_-]{16,}|Bearer " n8n/
```

A clean result means the JSONs are safe to commit. If you ever paste a key
into a node parameter, move it to n8n Credentials and re-export.
