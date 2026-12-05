"""PC Doctor — Python interpretation tests. Owner: Person 5. PLACEHOLDER.

Covers explain() and interpret() from diagnosis_interpreter.py:

- explain() standalone on diagnosis dicts (missing fields handled gracefully)
- interpret() structure: summary, per_cause, relationships, evidence_caveats
- GROUNDING tests: every justification/relationship must cite real matched
  rule IDs and symptom answers from the input — no invented content
- Relationship detection: shared_evidence, alternative_rules (e.g. R01 vs R02
  on S02, R19 vs R20 on S19), same_category
- Evidence caveats for unknown answers
- Empty/malformed diagnosis dicts handled gracefully
"""
