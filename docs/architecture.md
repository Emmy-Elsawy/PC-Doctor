# Architecture

Approach A — Structured Rule Facts + Custom Inference Engine (both implementations).

## Prolog (`Prolog/`)

- `knowledge_base.pl` — facts only: symptoms, categories, causes, rules (as data,
  e.g. `rule('R01', [yes('S01'), yes('S03'), no('S02')], 'C01').`), solutions,
  rule reasoning. No diagnostic logic.
- `inference_engine.pl` — custom reasoning: `diagnose(Answers, Results)`.
- `question_flow.pl` — category selection, symptom prompts, input validation.
- `main.pl` — terminal entry point; consults the other files before
  `initialization(main, main)`.

## Python (`Python/`)

- `knowledge_base.py` — structured data (dicts/lists); rules as data.
- `inference_engine.py` — custom reasoning: `diagnose(answers) -> list[dict]`.
- `explanation_engine.py` — `explain(diagnosis) -> str`.
- `app.py` + `ui/` — Streamlit interface.

## Data flow

User answers → normalize (yes/no/unknown; missing/invalid → unknown) → evaluate
all stored rules → collect matching causes → deduplicate (retain all rule IDs) →
attach supporting symptoms, explanation, solution → sort by cause ID → display.

Empty result set is a valid outcome ("not enough information").
