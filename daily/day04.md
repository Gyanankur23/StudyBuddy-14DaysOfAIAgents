# Day 4 — Chains & Workflows vs Agents

## Concept
A **workflow** is a fixed pipeline: prompt → LLM → parser, every step
deterministic. An **agent** decides its own steps at runtime — it can pick
tools, loop, and recover from errors. Workflows are predictable; agents are
flexible. Most production systems are workflows with one small agent inside.

## What I built
- `explain_chain` — explain a topic
- `study_chain` — explanation, then 3 revision bullets generated in parallel
  via `.batch()`
- `make_flashcards`, `make_quiz` — structured-output chains

## Challenge notes
- `.batch()` sends the 3 revision prompts concurrently — roughly 3x faster
  than sequential invokes for the same total tokens.
- Keep chains pure functions of their inputs; state lives in the app layer.

## LinkedIn draft
Day 4: workflows vs agents — a chain is a fixed pipeline, an agent chooses
its own steps. I used `.batch()` to generate 3 revision bullet sets in
parallel. Predictable first, agentic where it earns its complexity.
```
