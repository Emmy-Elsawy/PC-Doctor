# Gate 0 Completion Record — PC Doctor

## 1. Identification

- **Project:** PC Doctor — Computer Troubleshooting Expert System
- **Gate:** G0 — Specification Freeze
- **Status:** COMPLETED
- **Record date:** 2026-12-05

## 2. Purpose of Gate 0

Gate 0 exists to ensure the entire five-person team agrees on a single,
frozen specification before any implementation begins. Its purpose is to
eliminate ambiguity about symptoms, causes, rules, interfaces, tests,
ownership, and workflow — so that all work after this gate builds on an
identical, agreed foundation.

## 3. Completed specification items

The following items have been finalized and agreed by the team:

- **Five diagnostic categories:** Overheating, Power, Startup,
  Performance, Network.
- **22 symptoms** (S01–S22), each with ID, internal symbol, category,
  and question text.
- **20 possible causes** (C01–C20), each with ID, internal id, name,
  category, description, and linked rule.
- **20 diagnostic rules** (R01–R20) with frozen conditions and
  conclusions.
- **20 recommended solutions**, one per cause.
- **Three answer states:** `yes`, `no`, `unknown`. `unknown` satisfies
  neither positive nor negative rule conditions.
- **32 shared test cases** (T01–T32) plus implementation-specific
  defensive tests, frozen in `docs/test_cases.md`.
- **Five-person responsibility distribution** with exclusive file
  ownership per person.
- **GitHub branching and pull-request workflow** documented in
  `docs/contribution.md` and `GITHUB_GUIDE.md`.

Authoritative sources: `docs/knowledge_spec.md` (frozen knowledge
specification), `docs/test_cases.md` (frozen shared test suite), and the
final implementation plan (§3, §6–§12, §15).

## 4. Frozen technical agreements

The following technical decisions are frozen and must not be changed
without explicit team agreement via pull request:

- **Answer semantics:** `yes` satisfies positive conditions; `no`
  satisfies `NOT` conditions; `unknown` satisfies neither; unlisted
  symptoms are treated as `unknown`; invalid values/IDs are ignored.
- **Rule semantics:** all conditions of a rule must hold for the rule to
  fire; multiple matching rules produce multiple diagnoses; causes are
  deduplicated while retaining all matched rule IDs; results are ordered
  by cause ID.
- **Prolog Approach A:** structured rule facts stored as data in
  `Prolog/knowledge_base.pl` (Person 1) + a custom inference engine in
  `Prolog/inference_engine.pl` exposing `diagnose/2` (Person 2). Rule
  facts are data, not executable diagnostic clauses.
- **Python implementation:** independent structured knowledge
  representation in `Python/knowledge_base.py` (Person 4) + custom
  inference engine `diagnose(answers)` (Person 4). Python never calls
  Prolog; both implementations must produce equivalent results.
- **Python interpretation layer:** `diagnosis_interpreter.py` (Person 5)
  provides `explain(diagnosis)` and `interpret(diagnoses, answers)`
  under frozen signatures.
- **Public interfaces and result structure:** the answer formats,
  diagnosis result fields (`cause_id`, `matched_rule_ids`,
  `supporting_symptoms`, `explanation`, `recommended_solution`,
  ordering), and engine signatures agreed in the implementation plan
  (§7–§9) are frozen.
- **Repository structure and file ownership:** as defined in the
  implementation plan (§10) and `docs/contribution.md`.

## 5. Gate 0 exit criteria

Per the implementation plan (§14), Gate 0 exit requires that all five
team members confirm:

- Answer semantics
- The Approach A architecture
- File ownership assignments
- The shared test suite

## 6. Formal completion status

**Gate 0 — Specification Freeze: COMPLETED** as of 2026-12-05.

The shared specification, interfaces, test suite, ownership map, and
workflow are frozen. No further specification decisions are required
before implementation begins.

**Scope note:** Gate 0 completion covers specification freeze only.
It does **not** indicate completion of Gate 1 (environment and
repository setup), Gate 2 (core implementation), or any later gate.

## 7. Authorization to proceed

The team is authorized to proceed to **Gate 1 — Environment & Skeleton**:

- Install agreed tools (SWI-Prolog for Persons 1–3; Python 3.9+ and
  Streamlit for Persons 4–5; minimum versions per plan §21).
- Verify `swipl` runs and `streamlit run` launches a stub.
- Commit interface stubs on Day 1 morning so parallel work can begin
  against frozen signatures.

Implementation of knowledge bases, inference engines, question flow,
and UI proceeds under Gates 2–6 per the implementation plan schedule.

## 8. Team acknowledgment

The following roster acknowledges participation in Gate 0. Individual
signatures and sign-off dates are to be recorded by each member; this
document does not claim that all signatures have been collected.

| Person | Responsibility area | Acknowledgment |
|---|---|---|
| Person 1 | Prolog knowledge base | ____________________ |
| Person 2 | Prolog inference engine | ____________________ |
| Person 3 | Prolog interface & QA | ____________________ |
| Person 4 | Python knowledge & inference engine | ____________________ |
| Person 5 | Python interpretation, UI & integration | ____________________ |

## 9. Completion date

**2026-12-05**
