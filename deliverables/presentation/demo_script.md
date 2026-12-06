# PC Doctor — Demo Script & Run of Show

Owner: Person 3 (draft). All members review and rehearse.

Live demonstration plan per team plan §17: both implementations are shown
live with **identical inputs, in the same order**.

## Pre-flight checklist

- [ ] Fresh-clone launch verified for both apps (G6):
  - Prolog: `cd Prolog && swipl -s main.pl`
  - Python: `cd Python && pip install -r requirements.txt && streamlit run app.py`
- [ ] Terminal and browser both working; fallback screenshots ready
  (`deliverables/screenshots/`).
- [ ] Backup recorded repo state (git tag or copy of `deliverables/`).
- [ ] Rehearsed at least twice; timing fits the slot.

## Run of show

### 1. Intro (≈1 min)

- Show repo structure. State that both implementations share **one frozen
  knowledge specification**: 22 symptoms, 20 causes, 20 rules, 20 solutions.
- Emphasize: same knowledge, two independent implementations — results must be
  equivalent for identical inputs.

### 2. Prolog demo (≈3 min)

- Briefly show `Prolog/knowledge_base.pl` — facts only, rules as data
  (e.g. `diagnostic_rule('R01', [yes('S01'), yes('S03'), no('S02')], 'C01').`).
- Show `inference_engine.pl` — custom `diagnose/2`, Approach A reasoning.
- Run `swipl -s main.pl`; walk through **Scenario 1** answering prompts:
  - S01 unusually hot? → yes
  - S02 fan unusually loud? → no
  - S03 weak airflow? → yes
  - Remaining asked symptoms → no (or unknown where unsure)
- Expected: **C01 "Dust-blocked ventilation" via R01**, with supporting
  symptoms, explanation, and solution.
- Note the adaptive flow: only rule-relevant questions are asked.

### 3. Python demo (≈3 min)

- Show `Python/knowledge_base.py` (structured data), `inference_engine.py`
  (rule evaluation), `diagnosis_interpreter.py` (justification/interpretation).
- Run Streamlit; same **Scenario 1** answers in the UI.
- Expected: identical diagnosis — C01 via R01.

### 4. Scenario 2 — multiple diagnoses (≈2 min, both apps)

- Answers: S01=yes, S02=yes, S03=yes, S14=yes (others as needed).
- Expected in **both**: **C02 via R02 and C03 via R03** — multiple simultaneous
  diagnoses, causes deduplicated with all rule IDs retained.
- Highlight: rules R03/R16 span categories; the flows handle this correctly.

### 5. Scenario 3 — unknown / no diagnosis (≈1 min, both apps)

- All answers `unknown` (or empty input) → clean "no diagnosis / not enough
  information" result, not an error.
- Optional stronger variant: S07=yes with S20=unknown → still no diagnosis,
  demonstrating that `unknown` never satisfies a condition.

### 6. Architecture explanation (≈1 min)

- Both systems use **Approach A**: the same knowledge stored as data
  (Prolog facts vs. Python structures) evaluated by a **custom inference
  algorithm** in each language.
- Prolog supplies the runtime and fact/rule representation; the diagnostic
  reasoning is our own code in both cases. Python adds a polished Streamlit UI
  and generated explanations.
- **Do not** claim Python is more accurate or intelligent — the knowledge and
  results are equivalent (verified: 32/32 cross-implementation equivalence, see
  `docs/gate_4_completion.md`).

### 7. Tests (≈1 min)

- Prolog: `swipl` test run — diagnostics 5/5, user flow 16/16, inference 36/36.
- Python: pytest run — inference + interpretation + UI integration suites.

## Talking points

- `unknown` semantics: missing/invalid answers normalize to `unknown`;
  `unknown` never counts as `no`; negative conditions require explicit `no`.
- Supporting symptoms are reported for every diagnosis — full transparency.
- No confidence percentages anywhere — diagnoses are possibilities, not
  confirmed failures.
