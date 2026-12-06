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

import knowledge_base as kb
from diagnosis_interpreter import explain

VALID_STATES = {"yes", "no", "unknown"}


def _normalize_answers(answers: dict) -> dict:
    """Keep only real symptom IDs; coerce invalid states to "unknown"."""
    normalized = {}
    for symptom_id, state in answers.items():
        if symptom_id not in kb.SYMPTOMS:
            continue
        normalized[symptom_id] = state if state in VALID_STATES else "unknown"
    return normalized


def _rule_matches(rule: dict, answers: dict) -> bool:
    """A rule fires only when every condition matches the answers.

    Each condition is (required_state, symptom_id): "yes" conditions need a
    "yes" answer, "no" conditions (NOT in the spec) need an explicit "no".
    Missing symptoms read as "unknown" and never satisfy a condition.
    """
    return all(
        answers.get(symptom_id, "unknown") == required_state
        for required_state, symptom_id in rule["conditions"]
    )


def diagnose(answers: dict) -> list[dict]:
    """Return possible causes for the given symptom answers, sorted by cause_id."""
    normalized = _normalize_answers(answers)

    # cause_id -> {"rule_ids": [...], "supporting_symptoms": [...]}
    matched = {}
    for rule in kb.RULES:
        if not _rule_matches(rule, normalized):
            continue
        entry = matched.setdefault(rule["cause_id"], {"rule_ids": [], "supporting_symptoms": []})
        entry["rule_ids"].append(rule["id"])
        for _, symptom_id in rule["conditions"]:
            if symptom_id not in entry["supporting_symptoms"]:
                entry["supporting_symptoms"].append(symptom_id)

    results = []
    for cause_id in sorted(matched):
        cause = kb.CAUSES[cause_id]
        diagnosis = {
            "cause_id": cause_id,
            "cause_name": cause["name"],
            "matched_rule_ids": sorted(matched[cause_id]["rule_ids"]),
            "supporting_symptoms": matched[cause_id]["supporting_symptoms"],
            "recommended_solution": kb.SOLUTIONS[cause_id],
        }
        diagnosis["explanation"] = explain(diagnosis)
        results.append(diagnosis)
    return results
