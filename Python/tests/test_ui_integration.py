"""PC Doctor — Python UI & Integration Tests.

Owner: Person 5.

Exercises the full Streamlit application headlessly with
``streamlit.testing.v1.AppTest`` and isolated knowledge/engine fixtures.
Production files owned by Person 4 are never modified.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

import diagnosis_interpreter
import inference_engine
import knowledge_base as kb
from ui import questionnaire

APP_PATH = Path(__file__).resolve().parents[1] / "app.py"


# ---------------------------------------------------------------------------
# Isolated Test Fixtures (22 symptoms / 5 categories + compact fixture)
# ---------------------------------------------------------------------------

_FULL_22_SYMPTOMS = {
    "S01": {"symbol": "high_temperature", "category": "Overheating", "question": "Does your computer become unusually hot?"},
    "S02": {"symbol": "loud_fan", "category": "Overheating", "question": "Is the cooling fan unusually loud?"},
    "S03": {"symbol": "poor_airflow", "category": "Overheating", "question": "Do you notice weak airflow from the vents?"},
    "S04": {"symbol": "unexpected_shutdown", "category": "Overheating", "question": "Does your computer shut down unexpectedly?"},
    "S05": {"symbol": "battery_drains_fast", "category": "Power", "question": "Does the battery drain unusually quickly?"},
    "S06": {"symbol": "only_works_with_charger", "category": "Power", "question": "Does the laptop turn off when unplugged?"},
    "S07": {"symbol": "not_charging", "category": "Power", "question": "Does the battery fail to charge?"},
    "S08": {"symbol": "no_power", "category": "Power", "question": "Does the computer show no signs of power?"},
    "S09": {"symbol": "power_on_no_display", "category": "Startup", "question": "Does the computer turn on but show a blank screen?"},
    "S10": {"symbol": "boot_error", "category": "Startup", "question": "Do you see a boot error or operating system loading failure?"},
    "S11": {"symbol": "repeated_beep", "category": "Startup", "question": "Do you hear repeated beep sounds during startup?"},
    "S12": {"symbol": "frequent_crashes", "category": "Startup", "question": "Does your computer frequently freeze or crash?"},
    "S13": {"symbol": "slow_performance", "category": "Performance", "question": "Is your computer unusually slow?"},
    "S14": {"symbol": "high_cpu_usage", "category": "Performance", "question": "Is CPU usage unusually high?"},
    "S15": {"symbol": "insufficient_memory", "category": "Performance", "question": "Does your computer run out of available memory?"},
    "S16": {"symbol": "wifi_disabled", "category": "Network", "question": "Is Wi-Fi disabled or unavailable?"},
    "S17": {"symbol": "cannot_connect_wifi", "category": "Network", "question": "Can your computer detect Wi-Fi networks but not connect?"},
    "S18": {"symbol": "connected_no_internet", "category": "Network", "question": "Does Wi-Fi show connected but there is no internet?"},
    "S19": {"symbol": "other_devices_no_internet", "category": "Network", "question": "Do other devices also have no internet connection?"},
    "S20": {"symbol": "charger_fails_known_good_test", "category": "Power", "question": "Does the charger also fail when tested with a compatible working device?"},
    "S21": {"symbol": "external_monitor_works", "category": "Startup", "question": "Does an external monitor display an image when your laptop screen is blank?"},
    "S22": {"symbol": "background_apps_high", "category": "Performance", "question": "Are many background applications consuming significant resources?"},
}

_FULL_5_CATEGORIES = {
    "Overheating": ["S01", "S02", "S03", "S04"],
    "Power": ["S05", "S06", "S07", "S08", "S20"],
    "Startup": ["S09", "S10", "S11", "S12", "S21"],
    "Performance": ["S13", "S14", "S15", "S22"],
    "Network": ["S16", "S17", "S18", "S19"],
}


@pytest.fixture
def fixture_full_knowledge(monkeypatch):
    """Isolated 22-symptom / 5-category knowledge fixture."""
    monkeypatch.setattr(kb, "SYMPTOMS", dict(_FULL_22_SYMPTOMS), raising=False)
    monkeypatch.setattr(kb, "CATEGORIES", dict(_FULL_5_CATEGORIES), raising=False)
    monkeypatch.setattr(
        kb,
        "CAUSES",
        {
            "C01": {"name": "Dust-blocked ventilation", "category": "Overheating"},
            "C02": {"name": "Cooling fan malfunction", "category": "Overheating"},
        },
        raising=False,
    )
    monkeypatch.setattr(
        kb,
        "RULES",
        [
            {
                "id": "R01",
                "cause_id": "C01",
                "conditions": [("yes", "S01"), ("yes", "S03"), ("no", "S02")],
                "reasoning": "Overheating with weak airflow and quiet fan suggests dust.",
            },
            {
                "id": "R02",
                "cause_id": "C02",
                "conditions": [("yes", "S01"), ("yes", "S02"), ("yes", "S03")],
                "reasoning": "Overheating with loud fan and weak airflow suggests fan fault.",
            },
        ],
        raising=False,
    )
    monkeypatch.setattr(
        kb,
        "SOLUTIONS",
        {
            "C01": "Clean ventilation openings and remove dust safely.",
            "C02": "Inspect the cooling fan and cooling system.",
        },
        raising=False,
    )


@pytest.fixture
def fixture_knowledge(monkeypatch):
    """Compact isolated knowledge fixture for quick multi-category tests."""
    monkeypatch.setattr(
        kb,
        "SYMPTOMS",
        {
            "S01": {
                "symbol": "high_temperature",
                "category": "Overheating",
                "question": "Does your computer become unusually hot?",
            },
            "S02": {
                "symbol": "loud_fan",
                "category": "Overheating",
                "question": "Is the cooling fan unusually loud?",
            },
            "S13": {
                "symbol": "slow_performance",
                "category": "Performance",
                "question": "Is your computer unusually slow?",
            },
            "S09": {
                "symbol": "power_on_no_display",
                "category": "Startup",
                "question": "Does the computer turn on but show a blank screen?",
            },
        },
        raising=False,
    )
    monkeypatch.setattr(
        kb,
        "CATEGORIES",
        {
            "Overheating": ["S01", "S02"],
            "Performance": ["S13"],
            "Startup": ["S09"],
        },
        raising=False,
    )
    monkeypatch.setattr(
        kb,
        "CAUSES",
        {
            "C01": {"name": "Dust-blocked ventilation", "category": "Overheating"},
            "C02": {"name": "Cooling fan malfunction", "category": "Overheating"},
        },
        raising=False,
    )
    monkeypatch.setattr(
        kb,
        "RULES",
        [
            {
                "id": "R01",
                "cause_id": "C01",
                "conditions": [("yes", "S01"), ("no", "S02")],
                "reasoning": "Heat without a loud fan suggests blocked vents.",
            },
            {
                "id": "R02",
                "cause_id": "C02",
                "conditions": [("yes", "S01"), ("yes", "S02")],
                "reasoning": "Heat with a loud fan suggests fan failure.",
            },
        ],
        raising=False,
    )


@pytest.fixture
def sample_diagnoses():
    return [
        {
            "cause_id": "C01",
            "cause_name": "Dust-blocked ventilation",
            "matched_rule_ids": ["R01"],
            "supporting_symptoms": ["S01", "S02"],
            "explanation": "Matched rule R01 from S01=yes and S02=no.",
            "recommended_solution": "Clean ventilation openings safely.",
        },
        {
            "cause_id": "C02",
            "cause_name": "Cooling fan malfunction",
            "matched_rule_ids": ["R02"],
            "supporting_symptoms": ["S01", "S02"],
            "explanation": "Matched rule R02 from S01=yes and S02=yes.",
            "recommended_solution": "Inspect the cooling fan and cooling system.",
        },
    ]


def _patch_diagnose(monkeypatch, diagnoses, captured):
    def fake_diagnose(answers):
        captured["diagnose_answers"] = dict(answers)
        return [dict(d) for d in diagnoses]

    monkeypatch.setattr(
        inference_engine, "diagnose", fake_diagnose, raising=False
    )


def _patch_interpret(monkeypatch, captured, relationships=None, caveats=None):
    default_rels = [
        {
            "type": "shared_evidence",
            "cause_ids": ["C01", "C02"],
            "explanation": "C01 and C02 share symptom S01.",
        },
        {
            "type": "alternative_rules",
            "cause_ids": ["C01", "C02"],
            "explanation": "R01 requires S02=no while R02 requires S02=yes.",
        },
        {
            "type": "same_category",
            "cause_ids": ["C01", "C02"],
            "explanation": "C01 and C02 share category Overheating.",
        },
    ]
    default_caveats = ["S09 affects unresolved conditions in R09"]

    def fake_interpret(diagnoses, answers):
        captured["interpret_diagnoses"] = list(diagnoses)
        captured["interpret_answers"] = dict(answers)
        return {
            "summary": "Fixture interpretation summary.",
            "per_cause": [
                {
                    "cause_id": d.get("cause_id"),
                    "justification": f"Justification for {d.get('cause_id')}",
                    "key_evidence": ["S01: fixture evidence"],
                    "caveats": [f"Fixture caveat for {d.get('cause_id')}"],
                }
                for d in diagnoses
            ],
            "relationships": (
                default_rels if relationships is None else relationships
            ),
            "evidence_caveats": (
                default_caveats if caveats is None else caveats
            ),
        }

    monkeypatch.setattr(
        diagnosis_interpreter, "interpret", fake_interpret, raising=False
    )


def _button(at, label):
    matches = [b for b in at.button if b.label == label]
    assert matches, f"Button {label!r} not found. Available: {[b.label for b in at.button]}"
    return matches[0]


def _radio_by_symptom(at, symptom_id):
    marker = f"({symptom_id})"
    matches = [r for r in at.radio if marker in (r.label or "")]
    assert len(matches) == 1, f"Expected one radio for {symptom_id}"
    return matches[0]


def _start_app(monkeypatch, diagnoses, relationships=None, caveats=None):
    captured = {}
    _patch_diagnose(monkeypatch, diagnoses, captured)
    _patch_interpret(monkeypatch, captured, relationships, caveats)

    at = AppTest.from_file(str(APP_PATH), default_timeout=15)
    at.run()
    _button(at, "Start Diagnosis").click().run()
    return at, captured


def _complete_overheating_to_review(at):
    at.multiselect[0].set_value(["Overheating"]).run()
    _button(at, "Continue to Questions").click().run()
    _radio_by_symptom(at, "S01").set_value("Yes")
    _radio_by_symptom(at, "S02").set_value("No")
    at.run()
    _button(at, "Review Answers").click().run()


def _all_text(at):
    return "\n".join(
        [t.value or "" for t in at.title]
        + [s.value or "" for s in at.subheader]
        + [m.value or "" for m in at.markdown]
        + [c.value or "" for c in at.caption]
        + [i.value or "" for i in at.info]
        + [w.value or "" for w in at.warning]
        + [e.value or "" for e in at.error]
    )


# ---------------------------------------------------------------------------
# Unit tests — canonical answer construction and 22-symptom loading
# ---------------------------------------------------------------------------


def test_all_22_symptoms_and_5_categories_load_from_kb(fixture_full_knowledge):
    categories = questionnaire.get_categories()
    symptoms = questionnaire.get_symptoms()

    assert categories == ["Overheating", "Power", "Startup", "Performance", "Network"]
    assert len(symptoms) == 22
    assert set(symptoms) == {f"S{i:02d}" for i in range(1, 23)}


def test_questionnaire_exposes_only_yes_no_unknown():
    assert questionnaire.ANSWER_OPTIONS == ["Yes", "No", "I don't know"]
    assert questionnaire.ANSWER_LABELS == {
        "Yes": "yes",
        "No": "no",
        "I don't know": "unknown",
    }
    assert set(questionnaire.ANSWER_LABELS.values()) == {"yes", "no", "unknown"}


def test_build_answers_initializes_missing_symptoms_as_unknown(fixture_full_knowledge):
    answers = questionnaire.build_answers(["Overheating"], {"S01": "yes"})

    assert len(answers) == 22
    assert answers["S01"] == "yes"
    for sid in _FULL_22_SYMPTOMS:
        if sid != "S01":
            assert answers[sid] == "unknown"


def test_unselected_categories_never_become_negative(fixture_full_knowledge):
    answers = questionnaire.build_answers(
        ["Overheating"],
        {"S01": "yes", "S02": "no", "S13": "no", "S16": "yes"},
    )

    assert answers["S01"] == "yes"
    assert answers["S02"] == "no"
    # Unselected categories must stay unknown (never coerced to 'no' or 'yes').
    assert answers["S13"] == "unknown"
    assert answers["S16"] == "unknown"


def test_build_answers_rejects_invalid_states(fixture_knowledge):
    answers = questionnaire.build_answers(
        ["Overheating"], {"S01": "maybe", "S02": "YES"}
    )
    assert answers["S01"] == "unknown"
    assert answers["S02"] == "unknown"


# ---------------------------------------------------------------------------
# AppTest — full end-to-end UI & integration tests
# ---------------------------------------------------------------------------


def test_home_page_initializes_correctly(fixture_knowledge):
    at = AppTest.from_file(str(APP_PATH), default_timeout=15)
    at.run()

    text = _all_text(at)
    assert at.title[0].value == "PC Doctor"
    assert "Computer Troubleshooting Expert System" in text
    assert "Select categories" in text
    assert "Answer symptom questions" in text
    assert "Review findings" in text
    assert "does not replace professional hardware inspection" in text
    assert any(b.label == "Start Diagnosis" for b in at.button)
    assert not at.exception


def test_starting_diagnosis_initializes_fresh_session_state(
    monkeypatch, fixture_knowledge, sample_diagnoses
):
    at = AppTest.from_file(str(APP_PATH), default_timeout=15)
    at.run()
    # Simulate stale leftover session data on home before clicking Start Diagnosis.
    at.session_state["answers"] = {"S01": "yes"}
    at.session_state["diagnoses"] = sample_diagnoses
    at.session_state["raw_answers"] = {"S01": "yes"}

    _button(at, "Start Diagnosis").click().run()

    assert at.session_state["page"] == "questionnaire"
    assert at.session_state["questionnaire_step"] == "categories"
    assert at.session_state["answers"] == {}
    assert at.session_state["raw_answers"] == {}
    assert at.session_state["diagnoses"] == []


def test_category_selection_and_select_all_work(
    monkeypatch, fixture_full_knowledge, sample_diagnoses
):
    at, _ = _start_app(monkeypatch, sample_diagnoses)

    # Empty continue is blocked with a validation warning.
    _button(at, "Continue to Questions").click().run()
    assert at.session_state["questionnaire_step"] == "categories"
    assert any("select at least one category" in (w.value or "").lower() for w in at.warning)

    # Partial selection explains cross-category unknown semantics.
    at.multiselect[0].set_value(["Overheating"]).run()
    assert any("remain set to unknown" in (i.value or "").lower() for i in at.info)

    # Select all checkbox selects all 5 categories.
    at.checkbox[0].check().run()
    assert set(at.session_state["questionnaire_categories"]) == {
        "Overheating",
        "Power",
        "Startup",
        "Performance",
        "Network",
    }


def test_questionnaire_loads_all_22_symptoms_across_categories(
    monkeypatch, fixture_full_knowledge, sample_diagnoses
):
    at, _ = _start_app(monkeypatch, sample_diagnoses)
    at.checkbox[0].check().run()
    _button(at, "Continue to Questions").click().run()

    seen_sids: set[str] = set()
    for idx in range(5):
        for radio in at.radio:
            assert list(radio.options) == ["Yes", "No", "I don't know"]
            for sid in _FULL_22_SYMPTOMS:
                if f"({sid})" in (radio.label or ""):
                    seen_sids.add(sid)
        if idx < 4:
            _button(at, "Next Category").click().run()

    assert seen_sids == set(_FULL_22_SYMPTOMS)


def test_answers_persist_during_multi_category_navigation(
    monkeypatch, fixture_knowledge, sample_diagnoses
):
    at, _ = _start_app(monkeypatch, sample_diagnoses)
    at.multiselect[0].set_value(["Overheating", "Performance"]).run()
    _button(at, "Continue to Questions").click().run()

    # Answer Overheating (S01=Yes, S02=No), then move to Performance.
    _radio_by_symptom(at, "S01").set_value("Yes")
    _radio_by_symptom(at, "S02").set_value("No")
    at.run()
    _button(at, "Next Category").click().run()

    # Answer Performance (S13=I don't know), then navigate back to Overheating.
    _radio_by_symptom(at, "S13").set_value("I don't know").run()
    _button(at, "Previous Category").click().run()

    assert _radio_by_symptom(at, "S01").value == "Yes"
    assert _radio_by_symptom(at, "S02").value == "No"

    # Navigate forward again and verify Performance answer persisted.
    _button(at, "Next Category").click().run()
    assert _radio_by_symptom(at, "S13").value == "I don't know"


def test_diagnose_and_interpret_receive_canonical_answers(
    monkeypatch, fixture_knowledge, sample_diagnoses
):
    at, captured = _start_app(monkeypatch, sample_diagnoses)
    _complete_overheating_to_review(at)

    _button(at, "Analyze My Computer").click().run()

    assert at.session_state["page"] == "results"
    expected = {
        "S01": "yes",
        "S02": "no",
        "S13": "unknown",
        "S09": "unknown",
    }
    assert captured["diagnose_answers"] == expected
    assert captured["interpret_answers"] == expected
    assert captured["interpret_diagnoses"] == [dict(d) for d in sample_diagnoses]


def test_results_render_multiple_diagnoses_evidence_relationships_and_caveats(
    monkeypatch, fixture_knowledge, sample_diagnoses
):
    at, _ = _start_app(monkeypatch, sample_diagnoses)
    _complete_overheating_to_review(at)
    _button(at, "Analyze My Computer").click().run()

    text = _all_text(at)

    # Overall summary + multiple cause cards.
    assert "Fixture interpretation summary." in text
    assert "2 possible causes identified" in text
    assert "Dust-blocked ventilation" in text
    assert "Cooling fan malfunction" in text
    assert "C01" in text and "C02" in text
    assert "R01" in text and "R02" in text
    assert "Clean ventilation openings safely." in text
    assert "Inspect the cooling fan and cooling system." in text

    # Supporting symptoms include original KB question + Yes/No distinction.
    assert "Does your computer become unusually hot?" in text
    assert "Is the cooling fan unusually loud?" in text
    assert "Yes" in text and "No" in text

    # Interpreter justification + caveats.
    assert "Justification for C01" in text
    assert "Fixture caveat for C01" in text

    # All three relationship types rendered.
    assert "Shared Evidence" in text
    assert "Alternative Rules" in text
    assert "Same Category" in text
    assert "not confirmed simultaneous faults" in text.lower() or "alternatives rather than confirmed simultaneous" in text.lower()

    # Evidence caveats rendered.
    assert "Evidence Caveats" in text
    assert "S09 affects unresolved conditions in R09" in text
    assert not at.exception


def test_empty_diagnosis_results_render_graceful_empty_state(
    monkeypatch, fixture_knowledge
):
    at, _ = _start_app(monkeypatch, [], relationships=[], caveats=["S09 affects unresolved conditions"])
    _complete_overheating_to_review(at)
    _button(at, "Analyze My Computer").click().run()

    assert at.session_state["page"] == "results"
    text = _all_text(at)
    assert "Not enough information to identify a possible cause" in text
    assert "S09 affects unresolved conditions" in text
    assert any(b.label == "Review Answers" for b in at.button)
    assert any(b.label == "Start New Diagnosis" for b in at.button)
    assert not at.exception


def test_review_answers_preserves_session_and_restart_clears_session(
    monkeypatch, fixture_knowledge, sample_diagnoses
):
    at, _ = _start_app(monkeypatch, sample_diagnoses)
    _complete_overheating_to_review(at)
    _button(at, "Analyze My Computer").click().run()
    assert at.session_state["page"] == "results"

    # Review Answers preserves answers and returns to questionnaire.
    _button(at, "Review Answers").click().run()
    assert at.session_state["page"] == "questionnaire"
    assert at.session_state["raw_answers"]["S01"] == "yes"
    assert at.session_state["raw_answers"]["S02"] == "no"

    # Edit a category from review to confirm widgets rehydrate.
    _button(at, "Edit").click().run()
    assert _radio_by_symptom(at, "S01").value == "Yes"
    assert _radio_by_symptom(at, "S02").value == "No"

    # Resubmit and then Start New Diagnosis to clear state.
    _button(at, "Review Answers").click().run()
    _button(at, "Analyze My Computer").click().run()
    _button(at, "Start New Diagnosis").click().run()

    assert at.session_state["page"] == "home"
    assert at.session_state["answers"] == {}
    assert at.session_state["raw_answers"] == {}
    assert at.session_state["diagnoses"] == []
    assert at.session_state["interpretation"] is None
    assert "answer_S01" not in at.session_state


def test_missing_inference_engine_produces_safe_user_error(
    monkeypatch, fixture_knowledge
):
    monkeypatch.delattr(inference_engine, "diagnose", raising=False)
    captured = {}
    _patch_interpret(monkeypatch, captured)

    at = AppTest.from_file(str(APP_PATH), default_timeout=15)
    at.run()
    _button(at, "Start Diagnosis").click().run()
    _complete_overheating_to_review(at)
    _button(at, "Analyze My Computer").click().run()

    assert at.session_state["page"] == "questionnaire"
    assert at.error
    error_text = at.error[0].value
    assert "not available" in error_text.lower()
    assert "Traceback" not in error_text
    assert not at.exception


def test_engine_exception_produces_safe_user_error(
    monkeypatch, fixture_knowledge
):
    def broken_diagnose(_answers):
        raise ZeroDivisionError("internal bug")

    monkeypatch.setattr(inference_engine, "diagnose", broken_diagnose, raising=False)

    at = AppTest.from_file(str(APP_PATH), default_timeout=15)
    at.run()
    _button(at, "Start Diagnosis").click().run()
    _complete_overheating_to_review(at)
    _button(at, "Analyze My Computer").click().run()

    assert at.session_state["page"] == "questionnaire"
    assert at.error
    error_text = at.error[0].value
    assert "unexpected error" in error_text.lower()
    assert "ZeroDivisionError" not in error_text
    assert "Traceback" not in error_text
    assert not at.exception


def test_interpreter_exception_degrades_gracefully(
    monkeypatch, fixture_knowledge, sample_diagnoses
):
    captured = {}
    _patch_diagnose(monkeypatch, sample_diagnoses, captured)

    def broken_interpret(_diagnoses, _answers):
        raise RuntimeError("interpreter failure")

    monkeypatch.setattr(diagnosis_interpreter, "interpret", broken_interpret, raising=False)

    at = AppTest.from_file(str(APP_PATH), default_timeout=15)
    at.run()
    _button(at, "Start Diagnosis").click().run()
    _complete_overheating_to_review(at)
    _button(at, "Analyze My Computer").click().run()

    assert at.session_state["page"] == "results"
    text = _all_text(at)
    assert "Dust-blocked ventilation" in text
    assert "Traceback" not in text
    assert not at.exception


def test_missing_knowledge_base_displays_actionable_notice(monkeypatch):
    monkeypatch.delattr(kb, "SYMPTOMS", raising=False)
    monkeypatch.delattr(kb, "CATEGORIES", raising=False)

    at = AppTest.from_file(str(APP_PATH), default_timeout=15)
    at.run()
    _button(at, "Start Diagnosis").click().run()

    assert at.warning
    assert "knowledge base" in at.warning[0].value.lower()
    assert any(b.label == "Back to Home" for b in at.button)
    _button(at, "Back to Home").click().run()
    assert at.session_state["page"] == "home"
    assert not at.exception


def test_invalid_session_state_recovers_safely(fixture_knowledge):
    at = AppTest.from_file(str(APP_PATH), default_timeout=15)
    at.session_state["page"] = "nonexistent_page"
    at.session_state["answers"] = "corrupted"
    at.session_state["diagnoses"] = "corrupted"
    at.session_state["questionnaire_category_index"] = -99
    at.run()

    assert at.session_state["page"] == "home"
    assert at.session_state["answers"] == {}
    assert at.session_state["diagnoses"] == []
    assert at.session_state["questionnaire_category_index"] == 0
    assert not at.exception


def test_progress_separates_definite_yes_no_from_unknown(
    monkeypatch, fixture_knowledge, sample_diagnoses
):
    at, _ = _start_app(monkeypatch, sample_diagnoses)
    at.multiselect[0].set_value(["Overheating"]).run()
    _button(at, "Continue to Questions").click().run()

    # S01=Yes (definite), S02=I don't know (unknown, NOT definite).
    _radio_by_symptom(at, "S01").set_value("Yes")
    _radio_by_symptom(at, "S02").set_value("I don't know")
    at.run()

    metrics = {m.label: m.value for m in at.metric}
    assert metrics["Definite (Yes / No)"] == "1 / 2"
    assert metrics["Unknown / Unanswered"] == "1"


def test_malformed_knowledge_base_displays_safe_message(monkeypatch):
    monkeypatch.setattr(kb, "CATEGORIES", {"Overheating": ["S01"]}, raising=False)
    monkeypatch.setattr(kb, "SYMPTOMS", {"S01": {"category": "Overheating"}}, raising=False)

    at = AppTest.from_file(str(APP_PATH), default_timeout=15)
    at.run()
    _button(at, "Start Diagnosis").click().run()

    assert at.warning
    assert "malformed" in at.warning[0].value.lower()
    assert not at.exception


def test_real_interpreter_end_to_end_with_fixture_kb(
    monkeypatch, fixture_full_knowledge, sample_diagnoses
):
    captured = {}
    _patch_diagnose(monkeypatch, sample_diagnoses, captured)

    at = AppTest.from_file(str(APP_PATH), default_timeout=15)
    at.run()
    _button(at, "Start Diagnosis").click().run()
    _complete_overheating_to_review(at)
    _button(at, "Analyze My Computer").click().run()

    assert at.session_state["page"] == "results"
    text = _all_text(at)
    assert "The system identified 2 possible causes." in text
    assert "Shared Evidence" in text
    assert "Same Category" in text
    assert "Alternative Rules" in text
    assert not at.exception
