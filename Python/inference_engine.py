"""PC Doctor — Python inference engine. Owner: Person 4.

PLACEHOLDER — implement the custom reasoning algorithm per team plan section 8.
This file calls diagnosis_interpreter.explain() to fill the "explanation" field.

Public interface:
    diagnose(answers: dict) -> list[dict]

answers: {"S01": "yes"|"no"|"unknown", ...}  (missing/invalid -> unknown)
returns: list of dicts sorted by cause_id, one per unique cause, each with
    cause_id, cause_name, matched_rule_ids, supporting_symptoms,
    explanation, recommended_solution. Empty list when nothing matches.

TODO (Person 4):
    - [ ] Normalize answers (invalid state -> unknown, invalid ID ignored)
    - [ ] Iterate rule facts from knowledge_base.py
    - [ ] Apply yes/no/unknown + explicit-no negative semantics
    - [ ] Collect matches, dedup causes retaining all rule IDs
    - [ ] Sort by cause_id, assemble result dicts, call explain()
"""


def diagnose(answers: dict) -> list[dict]:
    """Stub — returns no diagnoses until the engine is implemented."""
    return []
