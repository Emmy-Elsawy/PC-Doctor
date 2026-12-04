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

- `knowledge_base.py` — frozen knowledge as structured data (Person 4)
- `inference_engine.py` — `diagnose(answers)` custom engine (Person 4)
- `explanation_engine.py` — `explain(diagnosis)` (Person 4)
- `app.py`, `ui/` — Streamlit interface (Person 5)
- `tests/` — engine tests (Person 4)

PLACEHOLDER — expand during implementation.
