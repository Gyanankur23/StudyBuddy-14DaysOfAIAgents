# Day 6 — Chat Memory & Trimming

## Concept
Chat models are stateless. "Memory" is just replaying history in the prompt.
Unbounded history blows up cost and latency and dilutes relevance, so we keep
the system prompt plus the most recent N turns.

## What I built
- `studybuddy/chat.py` with a StudyBuddy persona: friendly, encouraging, and
  always ends with one check-your-understanding question
- `trim_history()` keeps the system message plus `CHAT_RECENT_TURNS` (default
  6) recent messages
- `app.py` stores history in `st.session_state` as `HumanMessage`/`AIMessage`

## Challenge notes
- Token cost grows linearly with history; trimming keeps long sessions cheap.
- A summarised-long-term-memory layer is the natural v2 upgrade — compress old
  turns into a running summary instead of dropping them.

## LinkedIn draft
Day 6: chat "memory" is just trimmed history replayed into the prompt. I cap
it at the last 6 turns — cheap, relevant, and the persona prompt does the
heavy lifting for tone. Simple beats clever here.
```
