"""PC Doctor — Python inference engine. Owner: Person 4.

PLACEHOLDER — implement the custom reasoning algorithm per team plan §8.
This file calls explanation_engine.explain() to fill the "explanation" field.

Public interface:
    diagnose(answers: dict) -> list[dict]

answers: {"S01": "yes"|"no"|"unknown", ...}  (missing/invalid -> unknown)
returns: list of dicts sorted by cause_id, one per unique cause, each with
    cause_id, cause_name, matched_rule_ids, supporting_symptoms,
    explanation, recommended_solution. Empty list when nothing matches.
"""
