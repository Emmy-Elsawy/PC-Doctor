# PC Doctor — Final Project Report

**Computer Troubleshooting Expert System**
Two independent implementations · one frozen knowledge specification

*Draft by Person 3 — all members review before submission.*

---

## 1. Introduction

PC Doctor is a rule-based expert system that helps users diagnose common
computer problems through an interactive question-and-answer process. The
user answers yes/no/unknown questions about symptoms; the system matches the
answers against a frozen set of diagnostic rules and returns possible causes
with explanations and recommended solutions.

Diagnoses are presented as **possibilities, not confirmed failures** — the
system deliberately reports no confidence percentages.

## 2. Objectives

- Build a working diagnostic expert system in two independent implementations.
- Prove that the same expert knowledge produces **equivalent results** in both.
- Keep the knowledge specification frozen and identical across implementations.
- Deliver tested, documented, demo-ready software within two days.

## 3. Knowledge Specification

Frozen at Gate 0 (`docs/gate_0_completion.md`), mirrored identically in both
implementations (`docs/knowledge_spec.md`):

| Element | Count |
|---|---|
| Symptoms (S01–S22) | 22, across 5 categories |
| Categories | Overheating, Power, Startup, Performance, Network |
| Causes (C01–C20) | 20 |
| Diagnostic rules (R01–R20) | 20 |
| Solutions | 20 |

**Answer semantics:**

- Three states: `yes`, `no`, `unknown`.
- Missing or invalid answers normalize to `unknown`.
- `unknown` never satisfies a rule condition; negative conditions
  (`no(...)`) require an explicit `no`.
- Multiple causes may match simultaneously; causes are deduplicated with all
  contributing rule IDs retained.

## 4. Architecture — Approach A

Both implementations store knowledge **as data** and evaluate it with a
**custom inference engine** written in each language. No expert-system shell
or external AI framework is used.

### 4.1 Prolog implementation (`Prolog/`)

| File | Role |
|---|---|
| `knowledge_base.pl` | Facts only: symptoms, categories, causes, rules as data, solutions. No diagnostic logic. |
| `inference_engine.pl` | Custom reasoning: `diagnose(Answers, Results)` — rule evaluation, yes/no/unknown semantics, dedup. |
| `question_flow.pl` | Adaptive questioning: asks only symptoms still relevant to possible rules; input validation; results display. |
| `main.pl` | Terminal entry point and main menu. |

Interactive terminal application (`swipl -s main.pl`) with a main menu,
adaptive symptom prompts, and formatted diagnosis results.

### 4.2 Python implementation (`Python/`)

| File | Role |
|---|---|
| `knowledge_base.py` | Structured data (dicts/lists); rules as data. |
| `inference_engine.py` | Custom `diagnose(answers)`: normalization, rule matching, dedup, result assembly. |
| `diagnosis_interpreter.py` | `explain()` per-diagnosis justifications; `interpret()` cross-diagnosis relationships (shared evidence, alternative rules, same category). |
| `app.py`, `ui/` | Streamlit web interface. |

The Python implementation is fully independent — it never calls Prolog.

### 4.3 Data flow (both)

User answers → normalize (missing/invalid → `unknown`) → evaluate all rules →
collect matching causes → deduplicate (retain all rule IDs) → assemble
results → explain/interpret → display. An empty result set is a valid
outcome ("not enough information").

## 5. Team & Process

Five members with strict file ownership and a gated workflow:

- Feature branches (`prolog/*`, `python/*`) → pull requests → `develop` →
  `main`; no direct pushes to shared branches.
- Gates: G0 spec freeze → G1 environments → G2 knowledge & inference →
  G3 integration → G4 full testing → G5 quality & docs → G6 delivery.
- Gate records: `docs/gate_0_completion.md`, `docs/gate_4_completion.md`.

| Person | Area |
|---|---|
| 1 | Prolog knowledge base |
| 2 | Prolog inference engine |
| 3 | Prolog interface & QA, docs, deliverables |
| 4 | Python knowledge base & inference engine |
| 5 | Python interpretation, UI & integration |

## 6. Testing & Verification

### 6.1 Cross-implementation equivalence (Gate 4)

32 shared test cases (T01–T32) covering positive, negative, `unknown`,
multi-cause, no-match, and invalid-input scenarios were executed against both
implementations by `Python/tools/equivalence_checker.py`:

- Python: **32/32** pass · Prolog: **32/32** pass
- Python/Prolog signatures **identical on all 32 cases** — cause IDs and
  ordering, matched rule IDs, supporting symptoms, empty-result behavior.

Record: `docs/gate_4_completion.md` (completed 2026-12-05).

### 6.2 Prolog test suites

| Suite | Tests | Result |
|---|---|---|
| `tests/test_diagnostics.pl` | 5 | All pass |
| `tests/test_user_flow.pl` | 16 | All pass |
| `tests/test_inference.pl` | 36 | All pass |

### 6.3 Python test suites

`pytest Python/tests` — **35 passed** (`test_inference.py`,
`test_interpretation.py`, `test_ui_integration.py`).

### 6.4 Manual user-flow verification

`Prolog/tests/test_user_flow.md` checklist executed against the live
application on 2026-12-07: main menu handling, adaptive questioning, input
validation, results display, EOF handling, and empty-result UX — all verified
(see checklist for details).

## 7. Live Demonstration

Three scenarios are demonstrated live in both implementations with identical
inputs (full run-of-show in `deliverables/presentation/demo_script.md`):

1. **Basic overheating** (S01=yes, S03=yes, S02=no) → C01 via R01.
2. **Multiple diagnoses** (S01=yes, S02=yes, S03=yes, S14=yes) → C02 via R02
   **and** C03 via R03.
3. **Unknown / no diagnosis** (all `unknown`) → clean "not enough information".

## 8. Limitations & Known Decisions

- Diagnoses are rule-based possibilities; the system does not claim hardware
  certainty.
- `unknown` answers keep rules "possible" during questioning but can never
  satisfy a condition — conservative by design.
- The Prolog interface uses adaptive questioning (rule-relevance driven)
  rather than a separate category-selection step; this satisfies the
  multi-category requirement because rules spanning categories (R03, R16)
  remain reachable.
- S20 question wording was reviewed at G0; original wording retained.

## 9. Conclusion

PC Doctor demonstrates that a single frozen expert-knowledge specification
can be implemented correctly in two fundamentally different programming
paradms — declarative Prolog and imperative Python — with provably equivalent
results across all 32 shared test cases. The project was delivered on schedule
through a gated, ownership-based team workflow.

## 10. References

- `docs/project_overview.md` — project summary and principles
- `docs/knowledge_spec.md` — frozen knowledge specification
- `docs/test_cases.md` — shared test suite (T01–T32)
- `docs/architecture.md` — system architecture
- `docs/contribution.md` — git workflow and file ownership
- `docs/gate_0_completion.md`, `docs/gate_4_completion.md` — gate records
- `deliverables/presentation/` — slides outline and demo script
- `deliverables/screenshots/` — Python UI screenshots
