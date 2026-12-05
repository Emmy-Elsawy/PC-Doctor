"""PC Doctor — Python diagnosis interpreter. Owner: Person 5.

Expert-system interpretation and decision-support layer (Approach A).
This is NOT string formatting: it performs grounded analysis over the
diagnose() results and the knowledge base.

Public interfaces (frozen — see team plan section 8):

    explain(diagnosis: dict) -> str
        Per-cause justification built from matched_rule_ids,
        supporting_symptoms, cause_name, and rule reasoning.
        Must work standalone on any diagnosis dict.

    interpret(diagnoses: list[dict], answers: dict) -> dict
        Structured interpretation:
        {
          "summary": str,
          "per_cause": [{"cause_id", "justification", "key_evidence", "caveats"}],
          "relationships": [{"type", "cause_ids", "explanation"}],
          "evidence_caveats": [str],
        }
        Relationship types: "shared_evidence", "alternative_rules",
        "same_category".

GROUNDING RULE: every justification/relationship/caveat must cite actual
matched rule IDs and/or symptom answers from the input. Never introduce new
causes, rules, confidence scores, or diagnoses not produced by diagnose().

TODO (Person 5):
    - [ ] Load rule reasoning / symptom questions from knowledge_base.py
    - [ ] Implement explain()
    - [ ] Implement interpret() relationship detection
    - [ ] Evidence caveat generation (unknown answers may hide diagnoses)
"""
