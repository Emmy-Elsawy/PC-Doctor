# Architecture

Approach A — Structured Rule Facts + Custom Inference Engine (both implementations).

## Prolog (`Prolog/`)

- `knowledge_base.pl` — facts only: symptoms, categories, causes, rules (as data,
  e.g. `diagnostic_rule('R01', [yes('S01'), yes('S03'), no('S02')], 'C01').`), solutions,
  rule reasoning. No diagnostic logic.
- `inference_engine.pl` — custom reasoning: `diagnose(Answers, Results)`.
- `question_flow.pl` — adaptive symptom questioning (asks only symptoms still
  relevant to possible rules), yes/no/unknown prompts, input validation.
- `main.pl` — terminal entry point; consults the other files before
  `initialization(main, main)`.

## Python (`Python/`)

Two complementary expert-system components (Person 4 / Person 5):

- `knowledge_base.py` — structured data (dicts/lists); rules as data. (Person 4)
- `inference_engine.py` — custom reasoning: `diagnose(answers) -> list[dict]`.
  Answer normalization, rule matching, yes/no/unknown semantics, dedup,
  supporting evidence, result assembly. Calls `explain()` for the
  `"explanation"` field. (Person 4)
- `diagnosis_interpreter.py` — interpretation & decision support:
  `explain(diagnosis) -> str` and `interpret(diagnoses, answers) -> dict`.
  Per-cause justifications, cross-diagnosis relationship analysis
  (`shared_evidence`, `alternative_rules`, `same_category`), evidence caveats.
  Everything grounded in matched rule IDs and symptom answers — never invents
  diagnoses or confidence. (Person 5)
- `app.py` + `ui/` — Streamlit interface rendering diagnoses and interpretation.
  (Person 5)

## Data flow

User answers → normalize (yes/no/unknown; missing/invalid → unknown) → evaluate
all stored rules → collect matching causes → deduplicate (retain all rule IDs) →
assemble results → `explain()` per diagnosis → `interpret()` over the full result
set → display.

Empty result set is a valid outcome ("not enough information").
