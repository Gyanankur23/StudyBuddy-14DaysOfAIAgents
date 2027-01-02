# Day 13 — n8n AI Agent with Tools & Memory

## Concept
An n8n **AI Agent** node wraps an LLM with tools and memory: it decides which
tools to call, in what order, and how to answer. Simple Memory with a window
of 5 keeps the last 5 messages so follow-ups like "why?" work.

## What I built
- `n8n/day13-studybuddy-agent.json` — Chat Trigger → AI Agent
- Chat Model node (provider-agnostic; wire your key in n8n credentials)
- Simple Memory, window = 5
- Wikipedia tool + Calculator tool
- Persona system prompt: friendly StudyBuddy tutor that checks understanding

## Challenge notes
- Tool descriptions matter more than tool names — the agent picks tools by
  reading their descriptions, so write them like API docs.
- Window memory is cheap but forgetful; for longer sessions swap in a
  Postgres/Redis memory node later.
- The agent loop can call tools multiple times per message — that's the
  difference from a Basic LLM Chain.

## LinkedIn draft
Day 13: n8n AI Agent with Wikipedia + Calculator tools and a 5-message
memory window. The agent decides which tool to call per step — that's the
workflow-vs-agent difference made visible. Persona prompt keeps it friendly.
```
