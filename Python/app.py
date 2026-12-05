"""PC Doctor — Streamlit application entry point.

Owner: Person 5.

Coordinates the three views and diagnostic pipeline:

    Home -> Diagnostic Questionnaire -> diagnose() -> interpret() -> Results
                  ^_____________________________________________________|
                        (Review Answers / Start New Diagnosis)

Person 4's ``inference_engine.diagnose`` and Person 5's
``diagnosis_interpreter.interpret`` are imported lazily so the interface
remains launchable with clear, actionable error states if the engine is not
yet integrated on the current branch.
"""

from __future__ import annotations

import logging
from collections.abc import Mapping

import streamlit as st

from ui import (
    home,
    init_session_state,
    questionnaire,
    results,
    start_new_diagnosis_session,
)
from ui.components import render_brand_sidebar, render_top_header
from ui.styles import apply_styles

logger = logging.getLogger(__name__)


def _fallback_interpretation(diagnoses: list[dict]) -> dict:
    """Return a safe minimal interpretation when interpret() is unavailable."""
    count = len(diagnoses)
    summary = (
        "No possible cause was identified from the provided answers."
        if count == 0
        else (
            f"The system identified {count} possible cause(s), "
            "but detailed interpretation notes are currently unavailable."
        )
    )
    return {
        "summary": summary,
        "per_cause": [],
        "relationships": [],
        "evidence_caveats": [],
    }


def _normalize_interpretation(raw: object, diagnoses: list[dict]) -> dict:
    """Ensure all expected interpretation keys exist with valid container types."""
    if not isinstance(raw, Mapping):
        logger.warning(
            "interpret() returned unexpected type %s; using fallback.",
            type(raw).__name__,
        )
        return _fallback_interpretation(diagnoses)

    fallback = _fallback_interpretation(diagnoses)
    summary = raw.get("summary")
    per_cause = raw.get("per_cause")
    relationships = raw.get("relationships")
    evidence_caveats = raw.get("evidence_caveats")

    return {
        "summary": summary if isinstance(summary, str) and summary.strip() else fallback["summary"],
        "per_cause": list(per_cause) if isinstance(per_cause, list) else [],
        "relationships": list(relationships) if isinstance(relationships, list) else [],
        "evidence_caveats": (
            list(evidence_caveats) if isinstance(evidence_caveats, list) else []
        ),
    }


def run_diagnosis(answers: dict) -> tuple[list[dict], dict]:
    """Run ``inference_engine.diagnose()`` then ``diagnosis_interpreter.interpret()``.

    Returns ``(diagnoses, interpretation)``. Raises ``RuntimeError`` with a
    safe, user-facing message when the diagnostic engine is unavailable or
    fails. Interpretation failures are logged and degrade gracefully.
    """
    try:
        import inference_engine

        diagnose_fn = getattr(inference_engine, "diagnose", None)
    except Exception as exc:
        logger.exception("Failed to import inference_engine module.")
        raise RuntimeError(
            "The diagnostic inference engine could not be loaded. "
            "Verify that Person 4's inference_engine.py is integrated."
        ) from exc

    if not callable(diagnose_fn):
        logger.error(
            "inference_engine.diagnose is missing or not callable (still placeholder)."
        )
        raise RuntimeError(
            "The diagnostic inference engine is not available on this branch "
            "yet (inference_engine.diagnose is missing). Integrate Person 4's "
            "inference engine to enable live diagnosis."
        )

    try:
        raw_diagnoses = diagnose_fn(answers)
    except Exception as exc:
        logger.exception("inference_engine.diagnose() raised an unexpected error.")
        raise RuntimeError(
            "The diagnostic engine encountered an unexpected error while "
            "evaluating your symptoms. Your answers have been preserved."
        ) from exc

    if not isinstance(raw_diagnoses, (list, tuple)):
        logger.error(
            "diagnose() returned %s instead of a list of dicts.",
            type(raw_diagnoses).__name__,
        )
        raise RuntimeError(
            "The diagnostic engine returned an unexpected response format."
        )

    diagnoses = [dict(d) for d in raw_diagnoses if isinstance(d, Mapping)]

    try:
        from diagnosis_interpreter import interpret

        raw_interp = interpret(diagnoses, answers)
        interpretation = _normalize_interpretation(raw_interp, diagnoses)
    except Exception:
        logger.exception("diagnosis_interpreter.interpret() failed.")
        st.warning(
            "Diagnosis completed, but the interpretation layer could not "
            "analyze additional relationships or caveats."
        )
        interpretation = _fallback_interpretation(diagnoses)

    return diagnoses, interpretation


def main() -> None:
    """Configure and render the PC Doctor Streamlit application."""
    st.set_page_config(
        page_title="PC Doctor",
        layout="wide",
        initial_sidebar_state="auto",
    )

    apply_styles()
    init_session_state()

    page = st.session_state.get("page", "home")
    render_brand_sidebar(page)
    render_top_header(page)

    if page == "home":
        if home.render():
            start_new_diagnosis_session()
            st.rerun()

    elif page == "questionnaire":
        action = questionnaire.render()

        if action == "back":
            st.session_state["page"] = "home"
            st.rerun()

        elif action == "results":
            answers = st.session_state.get("answers") or {}
            try:
                diagnoses, interpretation = run_diagnosis(answers)
            except RuntimeError as exc:
                st.session_state["diagnosis_error"] = str(exc)
                st.error(str(exc))
            else:
                st.session_state["diagnoses"] = diagnoses
                st.session_state["interpretation"] = interpretation
                st.session_state["diagnosis_error"] = None
                st.session_state["page"] = "results"
                st.rerun()

    elif page == "results":
        results.render()


if __name__ == "__main__":
    main()
