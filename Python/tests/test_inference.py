"""PC Doctor — Python inference tests. Owner: Person 4.

Covers docs/test_cases.md T01-T32 plus defensive tests and the isolated
dedup fixture. Run with: python -m pytest test_inference.py
(or: python test_inference.py)

Note: diagnose() calls diagnosis_interpreter.explain() to fill the
"explanation" field — requires Person 5's stub/implementation to be present.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import inference_engine
import knowledge_base as kb

# (test_id, answers, expected [(cause_id, [matched_rule_ids]), ...])
TEST_CASES = [
    ("T01", {"S01": "yes", "S03": "yes", "S02": "no"}, [("C01", ["R01"])]),
    ("T02", {"S01": "yes", "S02": "yes", "S03": "yes"}, [("C02", ["R02"])]),
    ("T03", {"S01": "yes", "S14": "yes"}, [("C03", ["R03"])]),
    ("T04", {"S05": "yes", "S06": "yes"}, [("C05", ["R05"])]),
    ("T05", {"S07": "yes", "S20": "yes"}, [("C06", ["R06"])]),
    ("T06", {"S07": "yes", "S20": "no"}, [("C07", ["R07"])]),
    ("T07", {"S08": "yes"}, [("C08", ["R08"])]),
    ("T08", {"S09": "yes", "S11": "yes"}, [("C09", ["R09"])]),
    ("T09", {"S10": "yes", "S12": "yes"}, [("C11", ["R11"])]),
    ("T10", {"S09": "yes", "S21": "yes"}, [("C12", ["R12"])]),
    ("T11", {"S13": "yes", "S14": "yes", "S22": "no"}, [("C13", ["R13"])]),
    ("T12", {"S13": "yes", "S15": "yes"}, [("C14", ["R14"])]),
    ("T13", {"S13": "yes", "S14": "yes", "S22": "yes"}, [("C15", ["R15"])]),
    ("T14", {"S13": "yes", "S12": "yes"}, [("C16", ["R16"])]),
    ("T15", {"S16": "yes"}, [("C17", ["R17"])]),
    ("T16", {"S17": "yes"}, [("C18", ["R18"])]),
    ("T17", {"S18": "yes", "S19": "yes"}, [("C19", ["R19"])]),
    ("T18", {"S18": "yes", "S19": "no"}, [("C20", ["R20"])]),
    ("T19", {}, []),
    ("T20", {"S02": "yes", "S04": "yes", "S05": "yes"}, []),
    ("T21", {"S01": "yes", "S02": "yes", "S03": "yes", "S14": "yes"},
     [("C02", ["R02"]), ("C03", ["R03"])]),
    ("T22", {"S01": "yes", "S03": "yes", "S02": "unknown"}, []),
    ("T23", {"S07": "yes", "S20": "unknown"}, []),
    ("T24", {"S10": "yes", "S12": "unknown"}, []),
    ("T25", {"S18": "yes", "S19": "unknown"}, []),
    ("T26", {"S13": "yes", "S14": "yes", "S22": "unknown"}, []),
    ("T27", {"S01": "yes", "S04": "yes"}, [("C04", ["R04"])]),
    ("T28", {"S10": "yes", "S12": "no"}, [("C10", ["R10"])]),
    ("T29", {}, []),
    ("T30", {"S08": "maybe"}, []),
    ("T31", {"S09": "yes", "S11": "yes", "S21": "yes"},
     [("C09", ["R09"]), ("C12", ["R12"])]),
    ("T32", {"S01": "yes"}, []),
]


def _expected_supporting(cause_id, rule_ids):
    """Symptom IDs referenced by the given rules, in rule-condition order."""
    symptoms = []
    for rule in kb.RULES:
        if rule["id"] in rule_ids:
            for _, symptom_id in rule["conditions"]:
                if symptom_id not in symptoms:
                    symptoms.append(symptom_id)
    return symptoms


def check_case(test_id, answers, expected):
    results = inference_engine.diagnose(answers)

    # cause IDs and their order must match exactly
    actual_causes = [d["cause_id"] for d in results]
    expected_causes = [c for c, _ in expected]
    assert actual_causes == expected_causes, (
        f"{test_id}: causes {actual_causes} != expected {expected_causes}"
    )

    for diagnosis, (cause_id, rule_ids) in zip(results, expected):
        assert diagnosis["matched_rule_ids"] == rule_ids, (
            f"{test_id}/{cause_id}: rules {diagnosis['matched_rule_ids']} != {rule_ids}"
        )
        assert diagnosis["supporting_symptoms"] == _expected_supporting(cause_id, rule_ids), (
            f"{test_id}/{cause_id}: symptoms {diagnosis['supporting_symptoms']}"
        )
        assert isinstance(diagnosis["explanation"], str)
        assert diagnosis["recommended_solution"] == kb.SOLUTIONS[cause_id]


def test_all_shared_cases():
    for test_id, answers, expected in TEST_CASES:
        check_case(test_id, answers, expected)


def test_invalid_symptom_id_ignored():
    # S99 is not a real symptom -> ignored -> no diagnosis
    assert inference_engine.diagnose({"S99": "yes"}) == []


def test_invalid_state_normalized_to_unknown():
    # "maybe" is not a valid state -> unknown -> R08 needs "yes" -> no match
    assert inference_engine.diagnose({"S08": "maybe"}) == []


def test_result_sorted_by_cause_id():
    results = inference_engine.diagnose(
        {"S13": "yes", "S12": "yes", "S09": "yes", "S11": "yes", "S21": "yes"}
    )
    cause_ids = [d["cause_id"] for d in results]
    assert cause_ids == sorted(cause_ids)


def test_non_dict_input_returns_empty():
    # Parity with Prolog diagnose/2: non-list input -> no diagnoses
    assert inference_engine.diagnose(None) == []
    assert inference_engine.diagnose([]) == []
    assert inference_engine.diagnose("S01=yes") == []


def test_answer_states_are_case_sensitive_per_contract():
    # Contract states are exact lowercase tokens; "YES" is invalid -> unknown
    assert inference_engine.diagnose({"S08": "YES"}) == []
    assert inference_engine.diagnose({"S08": " yes "}) == []


def test_knowledge_base_conformance():
    # Frozen spec shape: 22 symptoms, 20 causes, 20 rules, 20 solutions
    assert len(kb.SYMPTOMS) == 22
    assert len(kb.CAUSES) == 20
    assert len(kb.RULES) == 20
    assert len(kb.SOLUTIONS) == 20
    # every rule points at a real cause and real symptom IDs with valid states
    assert len({r["id"] for r in kb.RULES}) == len(kb.RULES)  # unique rule IDs
    for rule in kb.RULES:
        assert rule["cause_id"] in kb.CAUSES
        for state, symptom_id in rule["conditions"]:
            assert state in ("yes", "no")
            assert symptom_id in kb.SYMPTOMS
    # every cause has a solution
    for cause_id in kb.CAUSES:
        assert cause_id in kb.SOLUTIONS


def test_dedup_fixture_two_rules_one_cause():
    """Two synthetic rules concluding the same cause -> one diagnosis
    retaining both rule IDs. Fixture lives only in this test file."""
    fake_rules = [
        {"id": "RT1", "cause_id": "C01",
         "conditions": [("yes", "S01")], "reasoning": "fixture rule 1"},
        {"id": "RT2", "cause_id": "C01",
         "conditions": [("yes", "S03")], "reasoning": "fixture rule 2"},
    ]
    original_rules = kb.RULES
    kb.RULES = original_rules + fake_rules
    try:
        results = inference_engine.diagnose({"S01": "yes", "S03": "yes"})
        c01 = [d for d in results if d["cause_id"] == "C01"]
        assert len(c01) == 1
        assert c01[0]["matched_rule_ids"] == ["RT1", "RT2"]
    finally:
        kb.RULES = original_rules


if __name__ == "__main__":
    test_all_shared_cases()
    test_invalid_symptom_id_ignored()
    test_invalid_state_normalized_to_unknown()
    test_result_sorted_by_cause_id()
    test_non_dict_input_returns_empty()
    test_answer_states_are_case_sensitive_per_contract()
    test_knowledge_base_conformance()
    test_dedup_fixture_two_rules_one_cause()
    print("All inference tests passed.")
