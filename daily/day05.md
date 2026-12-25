# Day 5 — Quiz Validation & Structured Outputs

## Concept
Structured output is only useful if the data is valid. The quiz schema
enforces 4 options and a `correct_index` in range — the UI can then trust
the payload completely.

## What I built
- `QuizQuestion.options` constrained with `min_length=4, max_length=4`
- `correct_index` bounded `ge=0, le=3`
- Quiz mode in `app.py` renders questions with radio buttons and grades
  instantly against `correct_index`

## Challenge notes
- Validation happens at the schema layer, so bad model output raises a
  `ValidationError` you can catch and retry — better than a broken UI.
- Strip option whitespace in a validator so `" Paris "` and `"Paris"` don't
  count as different answers.

## LinkedIn draft
Day 5: quiz generation with schema-enforced validation — exactly 4 options,
correct index clamped to 0–3. Bad model output fails loudly at parse time
instead of silently breaking the UI. Validation is a feature, not overhead.
```
