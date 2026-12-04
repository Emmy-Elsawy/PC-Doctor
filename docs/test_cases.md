# Shared Test Cases (FROZEN)

Rules for every test: symptoms not listed are `unknown`; expected results are
equivalent for Prolog and Python (cause IDs, ordering, `matched_rule_ids`, and
`supporting_symptoms` must match exactly).

Answer format: Prolog `answer('Sxx', yes|no|unknown)`; Python `{"Sxx": "yes"|"no"|"unknown"}`.

| Test | Explicit answers | Expected causes | Expected rules |
|---|---|---|---|
| T01 | S01=yes, S03=yes, S02=no | C01 | R01 |
| T02 | S01=yes, S02=yes, S03=yes | C02 | R02 |
| T03 | S01=yes, S14=yes | C03 | R03 |
| T04 | S05=yes, S06=yes | C05 | R05 |
| T05 | S07=yes, S20=yes | C06 | R06 |
| T06 | S07=yes, S20=no | C07 | R07 |
| T07 | S08=yes | C08 | R08 |
| T08 | S09=yes, S11=yes | C09 | R09 |
| T09 | S10=yes, S12=yes | C11 | R11 |
| T10 | S09=yes, S21=yes | C12 | R12 |
| T11 | S13=yes, S14=yes, S22=no | C13 | R13 |
| T12 | S13=yes, S15=yes | C14 | R14 |
| T13 | S13=yes, S14=yes, S22=yes | C15 | R15 |
| T14 | S13=yes, S12=yes | C16 | R16 |
| T15 | S16=yes | C17 | R17 |
| T16 | S17=yes | C18 | R18 |
| T17 | S18=yes, S19=yes | C19 | R19 |
| T18 | S18=yes, S19=no | C20 | R20 |
| T19 | (all 22 = unknown) | none | none |
| T20 | S02=yes, S04=yes, S05=yes | none | none |
| T21 | S01=yes, S02=yes, S03=yes, S14=yes | C02, C03 | R02, R03 |
| T22 | S01=yes, S03=yes, S02=unknown | none | none |
| T23 | S07=yes, S20=unknown | none | none |
| T24 | S10=yes, S12=unknown | none | none |
| T25 | S18=yes, S19=unknown | none | none |
| T26 | S13=yes, S14=yes, S22=unknown | none | none |
| T27 | S01=yes, S04=yes | C04 | R04 |
| T28 | S10=yes, S12=no | C10 | R10 |
| T29 | empty input | none | none |
| T30 | S08=maybe (invalid value) | none | none |
| T31 | S09=yes, S11=yes, S21=yes | C09, C12 | R09, R12 |
| T32 | S01=yes (only) | none | none |

Each test must also assert: `supporting_symptoms` correctness, presence of
`explanation` and `recommended_solution`, and result ordering by cause ID.

## Implementation-specific defensive tests

**Prolog boundary tests (Person 2):**

| ID | Input | Expected |
|---|---|---|
| PT-B1 | `answer('S08', maybe)` | invalid state → unknown → no diagnosis |
| PT-B2 | `answer('S99', yes)` | invalid symptom ID ignored → empty result |
| PT-B3 | `[answer('S08', no), answer('S08', yes)]` | first occurrence wins → no diagnosis |

**Dedup fixture (both engines, test-only):** two synthetic rules (e.g. RT1, RT2)
both concluding the same cause must yield one diagnosis retaining both rule IDs.
Fixture lives only inside test files — never in the production knowledge base.
