
import pytest

import knowledge_base as kb

from diagnosis_interpreter import (
    explain,
    interpret,
    _detect_relationships,
)


@pytest.fixture
def test_knowledge(monkeypatch):

    monkeypatch.setattr(kb, "SYMPTOMS", {
        "S01": {
            "question": "Is the computer unusually hot?",
            "category": "Overheating",
        },
        "S02": {
            "question": "Is the fan unusually loud?",
            "category": "Overheating",
        },
        "S03": {
            "question": "Is airflow weak?",
            "category": "Overheating",
        },
        "S14": {
            "question": "Is CPU usage unusually high?",
            "category": "Performance",
        },
    }, raising=False)

    monkeypatch.setattr(kb, "CAUSES", {
        "C01": {
            "name": "Dust-blocked ventilation",
            "category": "Overheating",
        },
        "C02": {
            "name": "Cooling fan malfunction",
            "category": "Overheating",
        },
        "C03": {
            "name": "Excessive system load",
            "category": "Overheating/Performance",
        },
    }, raising=False)

    monkeypatch.setattr(kb, "RULES", [
        {
            "id": "R01",
            "cause_id": "C01",
            "conditions": [
                ("yes", "S01"),
                ("yes", "S03"),
                ("no", "S02"),
            ],
            "reasoning": "Weak airflow with a normally behaving fan suggests blocked ventilation.",
        },
        {
            "id": "R02",
            "cause_id": "C02",
            "conditions": [
                ("yes", "S01"),
                ("yes", "S02"),
                ("yes", "S03"),
            ],
            "reasoning": "Overheating with a loud fan and weak airflow suggests fan malfunction.",
        },
        {
            "id": "R03",
            "cause_id": "C03",
            "conditions": [
                ("yes", "S01"),
                ("yes", "S14"),
            ],
            "reasoning": "High temperature and high CPU usage suggest excessive system load.",
        },
    ], raising=False)


def test_explain_generates_grounded_reasoning(test_knowledge):

    diagnosis = {
        "cause_id": "C02",
        "cause_name": "Cooling fan malfunction",
        "matched_rule_ids": ["R02"],
        "supporting_symptoms": ["S01", "S02", "S03"],
    }

    result = explain(diagnosis)

    assert isinstance(result, str)
    assert "R02" in result
    assert "Cooling fan malfunction" in result
    assert "fan malfunction" in result.lower()
    assert "S01" in result


def test_explain_handles_empty_diagnosis(test_knowledge):

    result = explain({})

    assert isinstance(result, str)
    assert "Unable to explain" in result


def test_interpret_detects_shared_evidence_and_same_category(
    test_knowledge
):

    diagnoses = [
        {
            "cause_id": "C02",
            "cause_name": "Cooling fan malfunction",
            "matched_rule_ids": ["R02"],
            "supporting_symptoms": ["S01", "S02", "S03"],
        },
        {
            "cause_id": "C03",
            "cause_name": "Excessive system load",
            "matched_rule_ids": ["R03"],
            "supporting_symptoms": ["S01", "S14"],
        },
    ]

    answers = {
        "S01": "yes",
        "S02": "yes",
        "S03": "yes",
        "S14": "yes",
    }

    result = interpret(diagnoses, answers)

    relationship_types = {
        item["type"]
        for item in result["relationships"]
    }

    assert "shared_evidence" in relationship_types
    assert "same_category" in relationship_types

    shared = [
        item for item in result["relationships"]
        if item["type"] == "shared_evidence"
    ]

    assert "S01" in shared[0]["explanation"]


def test_interpret_detects_alternative_rules(test_knowledge):

    diagnoses = [
        {
            "cause_id": "C01",
            "cause_name": "Dust-blocked ventilation",
            "matched_rule_ids": ["R01"],
            "supporting_symptoms": ["S01", "S03"],
        },
        {
            "cause_id": "C02",
            "cause_name": "Cooling fan malfunction",
            "matched_rule_ids": ["R02"],
            "supporting_symptoms": ["S01", "S03"],
        },
    ]

    answers = {
        "S01": "yes",
        "S02": "unknown",
        "S03": "yes",
    }

    result = interpret(diagnoses, answers)

    alternatives = [
        item for item in result["relationships"]
        if item["type"] == "alternative_rules"
    ]

    assert len(alternatives) == 1
    assert "R01" in alternatives[0]["explanation"]
    assert "R02" in alternatives[0]["explanation"]
    assert "S02" in alternatives[0]["explanation"]


def test_interpret_reports_unknown_evidence(test_knowledge):

    answers = {
        "S01": "yes",
        "S02": "unknown",
        "S03": "yes",
        "S14": "unknown",
    }

    result = interpret([], answers)

    assert isinstance(result["evidence_caveats"], list)

    caveat_text = " ".join(result["evidence_caveats"])

    assert "S02" in caveat_text
    assert "R01" in caveat_text


def test_interpret_handles_empty_results(test_knowledge):

    result = interpret([], {})

    assert result["per_cause"] == []
    assert result["relationships"] == []
    assert isinstance(result["summary"], str)
    assert isinstance(result["evidence_caveats"], list)


def test_interpret_handles_diagnoses_with_no_shared_category(
    monkeypatch, test_knowledge
):
    monkeypatch.setattr(
        kb,
        "CAUSES",
        {
            **kb.CAUSES,
            "C05": {
                "name": "Battery degradation",
                "category": "Power",
            },
        },
        raising=False,
    )
    monkeypatch.setattr(
        kb,
        "SYMPTOMS",
        {
            **kb.SYMPTOMS,
            "S05": {
                "question": "Does the battery drain unusually quickly?",
                "category": "Power",
            },
            "S06": {
                "question": "Does the laptop turn off when unplugged?",
                "category": "Power",
            },
        },
        raising=False,
    )
    monkeypatch.setattr(
        kb,
        "RULES",
        [
            *kb.RULES,
            {
                "id": "R05",
                "cause_id": "C05",
                "conditions": [("yes", "S05"), ("yes", "S06")],
                "reasoning": "Rapid battery drain plus unplug shutdown suggests battery degradation.",
            },
        ],
        raising=False,
    )

    diagnoses = [
        {
            "cause_id": "C02",
            "cause_name": "Cooling fan malfunction",
            "matched_rule_ids": ["R02"],
            "supporting_symptoms": ["S01", "S02", "S03"],
        },
        {
            "cause_id": "C05",
            "cause_name": "Battery degradation",
            "matched_rule_ids": ["R05"],
            "supporting_symptoms": ["S05", "S06"],
        },
    ]

    answers = {
        "S01": "yes",
        "S02": "yes",
        "S03": "yes",
        "S05": "yes",
        "S06": "yes",
    }

    result = interpret(diagnoses, answers)

    assert len(result["per_cause"]) == 2
    assert result["relationships"] == []


def test_interpret_detects_all_three_relationship_types_accurately(
    test_knowledge
):
    diagnoses = [
        {
            "cause_id": "C01",
            "cause_name": "Dust-blocked ventilation",
            "matched_rule_ids": ["R01"],
            "supporting_symptoms": ["S01", "S03", "S02"],
        },
        {
            "cause_id": "C02",
            "cause_name": "Cooling fan malfunction",
            "matched_rule_ids": ["R02"],
            "supporting_symptoms": ["S01", "S02", "S03"],
        },
    ]

    answers = {
        "S01": "yes",
        "S02": "no",
        "S03": "yes",
    }

    result = interpret(diagnoses, answers)
    by_type = {rel["type"]: rel for rel in result["relationships"]}

    assert set(by_type) == {
        "shared_evidence",
        "same_category",
        "alternative_rules",
    }
    assert "S01" in by_type["shared_evidence"]["explanation"]
    assert "S03" in by_type["shared_evidence"]["explanation"]
    assert "Overheating" in by_type["same_category"]["explanation"]
    assert "R01" in by_type["alternative_rules"]["explanation"]
    assert "R02" in by_type["alternative_rules"]["explanation"]
