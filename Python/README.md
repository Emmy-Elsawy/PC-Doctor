# PC Doctor — Python Implementation

Owner areas: Person 4 (knowledge + engines), Person 5 (UI + integration).

## Setup

```bash
cd Python
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Modules

Person 4 — knowledge representation & diagnostic inference:

- `knowledge_base.py` — frozen knowledge as structured data (rules as data)
- `inference_engine.py` — `diagnose(answers) -> list[dict]` custom engine
- `tests/test_inference.py` — engine tests

Person 5 — diagnostic interpretation, UI & integration:

- `diagnosis_interpreter.py` — `explain(diagnosis)` and
  `interpret(diagnoses, answers)` (justifications, relationship analysis,
  evidence caveats — all grounded in matched rules/evidence)
- `app.py`, `ui/` — Streamlit interface
- `tests/test_interpretation.py`, `tests/test_ui_integration.py`

PLACEHOLDER — expand during implementation.
