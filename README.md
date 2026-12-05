# PC Doctor — Computer Troubleshooting Expert System

PC Doctor diagnoses common computer and laptop problems through an interactive
question-and-answer process, producing possible causes and recommended solutions.

Two independent implementations of the same frozen knowledge specification:

| Implementation | Path | Stack |
|---|---|---|
| Prolog (primary) | `Prolog/` | SWI-Prolog — rule facts + custom inference engine |
| Python (advanced) | `Python/` | Python + Streamlit — structured knowledge + custom engine |

Both must produce equivalent diagnoses for identical answers. Python never calls Prolog.

## Quick start

```bash
# Prolog
cd Prolog && swipl -s main.pl

# Python
cd Python && pip install -r requirements.txt && streamlit run app.py
```

## Documentation

- `docs/project_overview.md` — project summary and constraints
- `docs/knowledge_spec.md` — frozen knowledge specification (22 symptoms, 20 causes, 20 rules, 20 solutions)
- `docs/test_cases.md` — shared test suite
- `docs/architecture.md` — system architecture
- `docs/contribution.md` — git workflow and contribution rules
- `docs/gate_0_completion.md` — Gate 0 specification freeze record (completed 2026-12-05)

## Team workflow

Five developers (Person 1–Person 5). All work happens on feature branches;
pull requests target `develop` and are reviewed before merging. See
`docs/contribution.md`.
