# PC Doctor — Presentation Outline

Owner: Person 3 (draft). All members review.

Slide-by-slide content for the final presentation. Detailed timing and
demo steps live in `demo_script.md`.

---

## Slide 1 — Title

**PC Doctor**
Computer Troubleshooting Expert System
Two independent implementations · one frozen knowledge spec

## Slide 2 — Problem & Goal

- Users experience PC problems but lack technical knowledge to diagnose them.
- Goal: an interactive expert system that asks about symptoms and returns
  possible causes with explanations and recommended solutions.
- Constraint: diagnoses are *possibilities*, not confirmed failures — no
  confidence percentages.

## Slide 3 — Knowledge Specification (frozen at Gate 0)

- **22 symptoms** (S01–S22) across 5 categories: Overheating, Power, Startup,
  Performance, Network.
- **20 causes**, **20 diagnostic rules**, **20 solutions**.
- Three answer states: `yes` / `no` / `unknown`.
  - Missing or invalid answers → `unknown`.
  - `unknown` never satisfies a condition; negative conditions require `no`.
- One spec, mirrored identically in both implementations.

## Slide 4 — Architecture: Approach A

- Knowledge stored **as data** (facts/structures), not embedded in logic.
- A **custom inference engine** in each language evaluates rules — no expert
  system shell, no external AI.
- Prolog: `knowledge_base.pl` facts + `inference_engine.pl` (`diagnose/2`).
- Python: `knowledge_base.py` + `inference_engine.py` (`diagnose`) +
  `diagnosis_interpreter.py` (`explain`/`interpret`) + Streamlit UI.

## Slide 5 — Prolog Implementation

- SWI-Prolog terminal application.
- Adaptive question flow: asks only symptoms still relevant to possible rules.
- Validates input; EOF handled gracefully.
- Files: `knowledge_base.pl`, `inference_engine.pl`, `question_flow.pl`,
  `main.pl`.

## Slide 6 — Python Implementation

- Python + Streamlit web UI.
- Same knowledge and same custom reasoning approach — fully independent
  (never calls Prolog).
- Adds `diagnosis_interpreter`: per-cause justifications and cross-diagnosis
  relationship analysis (shared evidence, alternative rules, same category).

## Slide 7 — Equivalence Guarantee

- 32 shared test cases (T01–T32): positive, negative, unknown, multi-cause,
  no-match, invalid-input normalization.
- **Gate 4 result: 32/32 pass in both implementations; identical signatures
  on all fields** — cause IDs and ordering, matched rule IDs, supporting
  symptoms, empty-result behavior (see `docs/gate_4_completion.md`).

## Slide 8 — Live Demo

- Scenario 1: basic overheating → C01 in both apps.
- Scenario 2: multiple simultaneous diagnoses → C02 + C03 in both apps.
- Scenario 3: all-unknown → clean "not enough information" in both apps.

## Slide 9 — Testing & Quality

- Prolog: diagnostics 5/5, user-flow 16/16, inference 36/36 plunit tests.
- Python: pytest suites for inference, interpretation, and UI integration.
- Manual user-flow checklist executed and signed off
  (`Prolog/tests/test_user_flow.md`).
- Screenshots of the Python UI in `deliverables/screenshots/`.

## Slide 10 — Team & Process

- 5 members, strict file ownership, feature branches → PRs → `develop`.
- Gates G0–G6: spec freeze → environments → core implementation →
  integration → full testing → quality/docs → delivery.
- Gate completion records in `docs/` (G0, G4).

## Slide 11 — Conclusion

- PC Doctor demonstrates that the same expert knowledge can be implemented
  correctly in two very different paradigms with provably equivalent results.
- Future work: richer explanation traces, additional categories, exportable
  reports.
