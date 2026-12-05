# PC Doctor — Python Implementation

PC Doctor is a rule-based computer troubleshooting expert system. Users answer guided **Yes / No / I don't know** questions about computer symptoms across five problem categories (Overheating, Power, Startup, Performance, Network). A custom inference engine evaluates the answers against expert-defined rules to identify **possible causes** (never confirmed hardware failures or confidence percentages) and provide grounded explanations and recommended solutions.

This implementation uses pure Python and Streamlit — no machine-learning models, external AI APIs, cloud services, or Prolog bridges.

---

## Architecture & Module Roles

The `Python/` implementation separates knowledge, reasoning, interpretation, and presentation:

- **Knowledge Base (`knowledge_base.py`, Owner: Person 4)**
  Encodes the frozen specification from `docs/knowledge_spec.md` as structured Python data: 22 symptoms (`S01`–`S22`), 5 categories, 20 causes (`C01`–`C20`), 20 rules (`R01`–`R20`), and 20 recommended solutions. Contains data only, no inference logic.
- **Inference Engine (`inference_engine.py`, Owner: Person 4)**
  Implements `diagnose(answers: dict) -> list[dict]`. Normalizes inputs (`yes`, `no`, `unknown`; missing/invalid values become `unknown`), applies explicit-`no` negative condition semantics, evaluates all rules, deduplicates causes while retaining all matched rule IDs, and returns results sorted by `cause_id`.
- **Diagnosis Interpreter (`diagnosis_interpreter.py`, Owner: Person 5)**
  Implements `explain(diagnosis: dict) -> str` and `interpret(diagnoses: list[dict], answers: dict) -> dict`. Produces grounded per-cause justifications, detects relationships between findings (`shared_evidence`, `alternative_rules`, `same_category`), and reports `evidence_caveats` for unresolved conditions caused by `unknown` answers.
- **Streamlit UI (`app.py` and `ui/`, Owner: Person 5)**
  - `app.py` — Application entry point, centralized page routing, diagnostic pipeline (`diagnose()` → `interpret()`), logging, and safe error handling.
  - `ui/__init__.py` — Centralized `st.session_state` initialization, validation, and reset helpers.
  - `ui/styles.py` — Shared light-theme CSS design system and stage header helpers.
  - `ui/home.py` — Landing view introducing the workflow and starting a fresh diagnostic session.
  - `ui/questionnaire.py` — Dynamic category multi-selection (with "Select all categories"), category-by-category symptom questions (`Yes` / `No` / `I don't know`), progress indicators, answer review step, and `Analyze My Computer` submission.
  - `ui/results.py` — Overall summary, per-cause diagnosis cards, supporting evidence with `Yes`/`No` distinction, explanations, recommended solutions, relationship analysis, evidence caveats, and graceful empty-result handling.

---

## Expected Folder Structure

```text
Python/
├── app.py
├── diagnosis_interpreter.py
├── inference_engine.py
├── knowledge_base.py
├── requirements.txt
├── README.md
├── ui/
│   ├── __init__.py
│   ├── home.py
│   ├── questionnaire.py
│   ├── results.py
│   └── styles.py
└── tests/
    ├── test_inference.py
    ├── test_interpretation.py
    └── test_ui_integration.py
```

---

## Installation & Running the Application

### Windows (PowerShell)

```powershell
cd Python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

### macOS / Linux (bash/zsh)

```bash
cd Python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Once started, open the local URL printed by Streamlit (typically `http://localhost:8501`) in a web browser.

---

## Running Tests

Run the test suite from inside the `Python/` directory:

```powershell
cd Python
python -m pytest tests -v
```

To run only Person 5's interpretation and UI integration suites:

```powershell
cd Python
python -m pytest tests/test_interpretation.py tests/test_ui_integration.py -v
```

UI integration tests use `streamlit.testing.v1.AppTest` with isolated knowledge-base and engine fixtures so Person 4's files are never modified.

---

## Integration Dependencies (Outside Person 5 Ownership)

- On the `python/interface` branch, `knowledge_base.py`, `inference_engine.py`, and `tests/test_inference.py` (owned by Person 4) remain placeholders until Person 4's `python/inference-engine` branch is merged into `develop` / `python/interface`.
- When `knowledge_base.py` or `inference_engine.diagnose()` is still a placeholder, the Streamlit interface launches cleanly and presents clear, actionable notices without exposing Python tracebacks or fabricating results.

---

## Troubleshooting

- **`ModuleNotFoundError: No module named 'knowledge_base'` during pytest**
  Run `pytest` from inside `Python/` (`cd Python`), not from the repository root, so Python resolves top-level modules (`knowledge_base`, `diagnosis_interpreter`, `inference_engine`, `ui`).
- **PowerShell script execution policy error on `Activate.ps1`**
  Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once in PowerShell, or invoke `.\.venv\Scripts\python.exe -m streamlit run app.py` directly.
- **"The diagnostic Knowledge Base is not loaded on this branch yet"**
  Person 4's `knowledge_base.py` and `inference_engine.py` have not yet been merged into your current branch. Merge `develop` or `python/inference-engine` once approved via PR.
- **Port 8501 already in use**
  Launch with another port: `streamlit run app.py --server.port 8502`.
