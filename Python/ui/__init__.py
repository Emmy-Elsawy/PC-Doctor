"""PC Doctor — Streamlit UI package and centralized session-state helpers.

Owner: Person 5.
"""

from __future__ import annotations

import logging
from typing import Any

import streamlit as st

logger = logging.getLogger(__name__)

VALID_PAGES = {"home", "questionnaire", "results"}
VALID_QUESTIONNAIRE_STEPS = {"categories", "questions", "review"}

ANSWER_KEY_PREFIX = "answer_"

_RESET_STATE_KEYS = {
    "page",
    "answers",
    "diagnoses",
    "interpretation",
    "diagnosis_error",
    "selected_categories",
    "select_all_categories",
    "questionnaire_categories",
    "questionnaire_step",
    "questionnaire_category_index",
    "raw_answers",
}


def _sanitize_session_state() -> None:
    """Repair malformed session-state entries without crashing the UI."""
    if st.session_state.get("page") not in VALID_PAGES:
        logger.warning(
            "Invalid page value in session_state (%r); resetting to 'home'.",
            st.session_state.get("page"),
        )
        st.session_state["page"] = "home"

    if st.session_state.get("questionnaire_step") not in VALID_QUESTIONNAIRE_STEPS:
        st.session_state["questionnaire_step"] = "categories"

    cat_idx = st.session_state.get("questionnaire_category_index")
    if not isinstance(cat_idx, int) or isinstance(cat_idx, bool) or cat_idx < 0:
        st.session_state["questionnaire_category_index"] = 0

    if not isinstance(st.session_state.get("answers"), dict):
        st.session_state["answers"] = {}

    if not isinstance(st.session_state.get("raw_answers"), dict):
        st.session_state["raw_answers"] = {}

    if not isinstance(st.session_state.get("questionnaire_categories"), list):
        st.session_state["questionnaire_categories"] = []

    if not isinstance(st.session_state.get("diagnoses"), list):
        st.session_state["diagnoses"] = []

    interp = st.session_state.get("interpretation")
    if interp is not None and not isinstance(interp, dict):
        st.session_state["interpretation"] = None


def init_session_state() -> None:
    """Create and validate default session-state entries used across pages."""
    st.session_state.setdefault("page", "home")
    st.session_state.setdefault("answers", {})
    st.session_state.setdefault("raw_answers", {})
    st.session_state.setdefault("questionnaire_categories", [])
    st.session_state.setdefault("questionnaire_step", "categories")
    st.session_state.setdefault("questionnaire_category_index", 0)
    st.session_state.setdefault("diagnoses", [])
    st.session_state.setdefault("interpretation", None)
    st.session_state.setdefault("diagnosis_error", None)
    _sanitize_session_state()


def reset_session_state(target_page: str = "home") -> None:
    """Clear all diagnostic state and navigate to ``target_page``."""
    for key in list(st.session_state.keys()):
        if key in _RESET_STATE_KEYS or str(key).startswith(ANSWER_KEY_PREFIX):
            del st.session_state[key]
    init_session_state()
    st.session_state["page"] = target_page if target_page in VALID_PAGES else "home"


def start_new_diagnosis_session() -> None:
    """Initialize a fresh diagnostic session and open the questionnaire."""
    reset_session_state(target_page="questionnaire")


def get_session_value(key: str, default: Any = None) -> Any:
    """Safely retrieve a session-state value."""
    return st.session_state.get(key, default)
