# Day 3 — Pydantic Schemas for Structured Output

## Concept
LLMs return text; apps need data. `with_structured_output` uses the schema to
constrain generation, so `make_flashcards` returns a typed `FlashcardSet`
instead of hoping the model formats JSON nicely.

## What I built
- `Flashcard` / `FlashcardSet`
- `QuizQuestion` with exactly 4 options and `correct_index` validated to 0–3
- `QuizSet` container

## Model comparison (challenge notes)

| Aspect            | Groq llama-3.3-70b | Gemini 2.0 Flash | Ollama llama3.1 |
|-------------------|--------------------|------------------|-----------------|
| Cost              | Free tier          | Free tier        | Free (local)    |
| Latency           | Very fast          | Fast             | Depends on HW   |
| Structured output | Reliable           | Reliable         | Varies by size  |
| Best for          | Quick iteration    | Default choice   | Privacy/offline |

## Notes
- `correct_index` uses `Field(ge=0, le=3)` so an out-of-range answer fails
  validation instead of silently corrupting the quiz UI.
- Pydantic v2 `field_validator` strips whitespace from options before checks.

## LinkedIn draft
Day 3: Pydantic v2 schemas + `with_structured_output` means flashcards and
quizzes come back as typed objects — no regex parsing of markdown. The model
comparison table in my notes helped pick Gemini as default.
```
