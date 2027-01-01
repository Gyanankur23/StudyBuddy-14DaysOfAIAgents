# Day 12 — n8n Intro: Workflow vs Agent

## Concept
n8n workflows are visual LangChain-style pipelines: nodes for triggers, HTTP
calls, LLM chains, and tools. Day 12's workflow is deliberately simple —
Manual Trigger → HTTP Request (Wikipedia summary) → Edit Fields → Basic LLM
Chain — to learn the node model before adding agents.

## What I built
- `n8n/day12-intro-workflow.json` — a credential-free importable skeleton
- `n8n/README.md` — credential wiring + secret-scan instructions

## Challenge notes
- n8n stores credentials server-side, not in workflow JSON — that's why the
  exported files contain zero secrets and are safe to commit.
- The HTTP node hits Wikipedia's REST summary endpoint; Edit Fields reshapes
  the response; the LLM chain composes a friendly answer from it.
- Always diff exported JSON before committing — pasted headers or auth tokens
  occasionally sneak into HTTP nodes.

## LinkedIn draft
Day 12: first n8n workflow — Manual Trigger → Wikipedia HTTP → Edit Fields →
LLM Chain. Credentials live server-side so the exported JSON is safe to
commit. Visual pipelines make the agent mental model click.
```
