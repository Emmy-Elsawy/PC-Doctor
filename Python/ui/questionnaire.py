"""PC Doctor — Streamlit Diagnostic Questionnaire.

Owner: Person 5.

Implements a guided three-step diagnostic questionnaire driven dynamically
by ``knowledge_base.py``:
1. Category selection (with a "Select all categories" toggle and
   cross-category unknown-semantics guidance).
2. Category-by-category symptom questions using selectable Yes / No /
   I don't know answer tiles, progress tracking, and Previous / Next flow.
3. Structured answer review before submitting ``Analyze My Computer``.
"""

from __future__ import annotations

import logging
from collections.abc import Mapping
from html import escape

import streamlit as st

import knowledge_base as kb
from ui.components import card, meta_badge_html, render_evidence_row

logger = logging.getLogger(__name__)

VALID_ANSWER_STATES = {"yes", "no", "unknown"}

# Choices shown to the user, mapped to canonical engine states.
ANSWER_LABELS = {
    "Yes": "yes",
    "No": "no",
    "I don't know": "unknown",
}

STATE_TO_LABEL = {state: label for label, state in ANSWER_LABELS.items()}

ANSWER_OPTIONS = ["Yes", "No", "I don't know"]

CATEGORY_WIDGET_KEY = "selected_categories"
SELECT_ALL_WIDGET_KEY = "select_all_categories"
ANSWER_KEY_PREFIX = "answer_"

# Plain (non-widget) session-state keys surviving step & page transitions.
CATEGORIES_STATE_KEY = "questionnaire_categories"
RAW_ANSWERS_STATE_KEY = "raw_answers"
STEP_STATE_KEY = "questionnaire_step"
CATEGORY_INDEX_STATE_KEY = "questionnaire_category_index"

_BACK = "back"
_RESULTS = "results"


def get_categories() -> list[str]:
    """Return the category names defined in the knowledge base."""
    categories = getattr(kb, "CATEGORIES", None)
    if not isinstance(categories, Mapping):
        return []
    return [str(name) for name in categories]


def get_symptoms() -> dict[str, dict]:
    """Return validated symptom entries defined in the knowledge base."""
    symptoms = getattr(kb, "SYMPTOMS", None)
    if not isinstance(symptoms, Mapping):
        return {}
    valid: dict[str, dict] = {}
    for sid, entry in symptoms.items():
        if isinstance(entry, Mapping):
            valid[str(sid)] = dict(entry)
    return valid


def validate_knowledge_base() -> tuple[bool, str | None]:
    """Check whether the Knowledge Base has usable categories and symptoms."""
    raw_categories = getattr(kb, "CATEGORIES", None)
    raw_symptoms = getattr(kb, "SYMPTOMS", None)

    if not isinstance(raw_categories, Mapping) or not isinstance(raw_symptoms, Mapping):
        logger.warning(
            "Knowledge base tables missing or invalid (CATEGORIES=%s, SYMPTOMS=%s).",
            type(raw_categories).__name__,
            type(raw_symptoms).__name__,
        )
        return (
            False,
            "The diagnostic Knowledge Base is not loaded on this branch yet. "
            "Symptom questions require Person 4's knowledge_base.py data.",
        )

    categories = get_categories()
    symptoms = get_symptoms()
    if not categories or not symptoms:
        logger.warning(
            "Knowledge base is empty (categories=%d, symptoms=%d).",
            len(categories),
            len(symptoms),
        )
        return (
            False,
            "The Knowledge Base contains no categories or symptom definitions yet.",
        )

    for sid, entry in symptoms.items():
        question = entry.get("question")
        if not isinstance(question, str) or not question.strip():
            logger.error("Malformed symptom entry %r: missing question.", sid)
            return (
                False,
                f"Knowledge Base data for symptom '{sid}' is malformed "
                "(missing question text).",
            )

    return True, None


def category_symptom_ids(category: str) -> list[str]:
    """Return the symptom IDs belonging to one category, in order."""
    categories = getattr(kb, "CATEGORIES", None)
    if not isinstance(categories, Mapping):
        return []
    raw_ids = categories.get(category, [])
    if not isinstance(raw_ids, (list, tuple)):
        return []
    symptoms = get_symptoms()
    return [str(sid) for sid in raw_ids if str(sid) in symptoms]


def selected_symptom_ids(categories) -> list[str]:
    """Return deduplicated symptom IDs for the selected categories."""
    ids: list[str] = []
    for category in categories or []:
        for sid in category_symptom_ids(str(category)):
            if sid not in ids:
                ids.append(sid)
    return ids


def normalize_answer_state(value: object) -> str:
    """Convert a label or state string into a canonical answer state."""
    if isinstance(value, str):
        if value in ANSWER_LABELS:
            return ANSWER_LABELS[value]
        lowered = value.strip().lower()
        if lowered in VALID_ANSWER_STATES:
            return lowered
    return "unknown"


def build_answers(categories, overrides: dict | None = None) -> dict[str, str]:
    """Build the canonical answers dict expected by ``diagnose()``.

    Every known symptom is initialized to ``"unknown"``. Only symptoms that
    belong to the currently selected categories may be overridden; symptoms
    from unselected categories always remain ``"unknown"``. Invalid states
    are coerced to ``"unknown"``.
    """
    symptoms = get_symptoms()
    overrides = overrides or {}

    answers = {sid: "unknown" for sid in symptoms}

    for sid in selected_symptom_ids(categories):
        if sid not in answers:
            continue
        state = overrides.get(sid, "unknown")
        answers[sid] = state if state in VALID_ANSWER_STATES else "unknown"

    return answers


def _sync_single_answer(symptom_id: str) -> None:
    """Persist one symptom widget change into plain session state."""
    label = st.session_state.get(f"{ANSWER_KEY_PREFIX}{symptom_id}")
    raw_answers = dict(st.session_state.get(RAW_ANSWERS_STATE_KEY) or {})
    if label in ANSWER_LABELS:
        raw_answers[symptom_id] = ANSWER_LABELS[label]
    st.session_state[RAW_ANSWERS_STATE_KEY] = raw_answers


def _restore_widget_state(symptom_ids: list[str]) -> None:
    """Rehydrate answer widgets from persisted raw answers."""
    raw_answers = st.session_state.get(RAW_ANSWERS_STATE_KEY) or {}
    for sid in symptom_ids:
        key = f"{ANSWER_KEY_PREFIX}{sid}"
        if key not in st.session_state and sid in raw_answers:
            state = normalize_answer_state(raw_answers[sid])
            label = STATE_TO_LABEL.get(state)
            if label:
                st.session_state[key] = label


def _persist_widget_state(symptom_ids: list[str]) -> None:
    """Mirror current category widget values into plain session state."""
    raw_answers = dict(st.session_state.get(RAW_ANSWERS_STATE_KEY) or {})
    for sid in symptom_ids:
        label = st.session_state.get(f"{ANSWER_KEY_PREFIX}{sid}")
        if label in ANSWER_LABELS:
            raw_answers[sid] = ANSWER_LABELS[label]
    st.session_state[RAW_ANSWERS_STATE_KEY] = raw_answers


def _snapshot_all_answer_widgets() -> None:
    """Persist any active answer_* widget values before a step change."""
    raw_answers = dict(st.session_state.get(RAW_ANSWERS_STATE_KEY) or {})
    for key, label in list(st.session_state.items()):
        if isinstance(key, str) and key.startswith(ANSWER_KEY_PREFIX):
            sid = key[len(ANSWER_KEY_PREFIX):]
            if label in ANSWER_LABELS:
                raw_answers[sid] = ANSWER_LABELS[label]
    st.session_state[RAW_ANSWERS_STATE_KEY] = raw_answers


def _go_to_step(step: str, category_index: int | None = None) -> None:
    """Callback to transition questionnaire step cleanly in a single run."""
    if st.session_state.get("_results_review_navigation"):
        return
    _snapshot_all_answer_widgets()
    st.session_state[STEP_STATE_KEY] = step
    if category_index is not None:
        st.session_state[CATEGORY_INDEX_STATE_KEY] = category_index


def _continue_from_categories() -> None:
    """Callback for Continue to Questions when categories are selected."""
    selected = st.session_state.get(CATEGORIES_STATE_KEY) or []
    if selected:
        st.session_state[CATEGORY_INDEX_STATE_KEY] = 0
        st.session_state[STEP_STATE_KEY] = "questions"
        st.session_state.pop("category_validation_error", None)
    else:
        st.session_state["category_validation_error"] = True


def _current_state_for_symptom(sid: str) -> tuple[str, bool]:
    """Return ``(canonical_state, was_explicitly_selected)`` for one symptom."""
    widget_label = st.session_state.get(f"{ANSWER_KEY_PREFIX}{sid}")
    if widget_label in ANSWER_LABELS:
        return ANSWER_LABELS[widget_label], True

    raw_answers = st.session_state.get(RAW_ANSWERS_STATE_KEY) or {}
    if sid in raw_answers:
        return normalize_answer_state(raw_answers[sid]), True

    return "unknown", False


def _compute_progress(symptom_ids: list[str]) -> dict[str, int]:
    """Count definite Yes/No answers vs Unknown/unanswered symptoms."""
    definite = 0
    explicit_unknown = 0
    unanswered = 0

    for sid in symptom_ids:
        state, selected = _current_state_for_symptom(sid)
        if not selected:
            unanswered += 1
        elif state in {"yes", "no"}:
            definite += 1
        else:
            explicit_unknown += 1

    return {
        "total": len(symptom_ids),
        "definite": definite,
        "explicit_unknown": explicit_unknown,
        "unanswered": unanswered,
        "unknown_total": explicit_unknown + unanswered,
    }


def _on_toggle_select_all(all_categories: list[str]) -> None:
    """Sync all category cards when the select-all control changes."""
    checked = bool(st.session_state.get(SELECT_ALL_WIDGET_KEY, False))
    updated = list(all_categories) if checked else []
    st.session_state[CATEGORY_WIDGET_KEY] = updated
    st.session_state[CATEGORIES_STATE_KEY] = updated
    for index, category in enumerate(all_categories):
        st.session_state[f"category_card_{index}"] = checked
    st.session_state.pop("category_validation_error", None)


def _on_category_card_change(all_categories: list[str]) -> None:
    """Persist selected card widgets while preserving category order."""
    selected = [
        category for index, category in enumerate(all_categories)
        if st.session_state.get(f"category_card_{index}", False)
    ]
    st.session_state[CATEGORIES_STATE_KEY] = selected
    st.session_state[CATEGORY_WIDGET_KEY] = selected
    st.session_state[SELECT_ALL_WIDGET_KEY] = (
        bool(all_categories) and set(selected) == set(all_categories)
    )
    if selected:
        st.session_state.pop("category_validation_error", None)


def _on_multiselect_change(all_categories: list[str]) -> None:
    """Keep legacy widget state synchronized for saved sessions and tests."""
    selected = [
        category for category in (st.session_state.get(CATEGORY_WIDGET_KEY) or [])
        if category in all_categories
    ]
    st.session_state[CATEGORIES_STATE_KEY] = selected
    st.session_state[SELECT_ALL_WIDGET_KEY] = bool(all_categories) and set(selected) == set(all_categories)
    for index, category in enumerate(all_categories):
        st.session_state[f"category_card_{index}"] = category in selected
    if selected:
        st.session_state.pop("category_validation_error", None)


def _render_step_banner(step_label: str, title: str, description: str) -> None:
    """Render a consistent header for the current questionnaire step."""
    st.markdown(
        meta_badge_html(step_label, tone="accent"),
        unsafe_allow_html=True,
    )
    st.subheader(title)
    st.caption(description)


def _render_category_selection(all_categories: list[str]) -> str | None:
    """Render Step 1 with selectable category cards."""
    with card():
        _render_step_banner(
            "Step 1 of 3 · Category Selection",
            "Select Problem Categories",
            "Choose one or more areas related to the issue you are experiencing. "
            "Some diagnostic rules evaluate symptoms across multiple categories.",
        )

        stored = [
            cat
            for cat in (st.session_state.get(CATEGORIES_STATE_KEY) or [])
            if cat in all_categories
        ]
        if CATEGORY_WIDGET_KEY not in st.session_state:
            st.session_state[CATEGORY_WIDGET_KEY] = list(stored)
        if SELECT_ALL_WIDGET_KEY not in st.session_state:
            st.session_state[SELECT_ALL_WIDGET_KEY] = (
                bool(all_categories) and set(stored) == set(all_categories)
            )
        for index, category in enumerate(all_categories):
            st.session_state.setdefault(f"category_card_{index}", category in stored)

        st.checkbox(
            "Select all categories",
            key=SELECT_ALL_WIDGET_KEY,
            on_change=_on_toggle_select_all,
            args=(all_categories,),
        )

        descriptions = {
            "Overheating": ("🌡️", "Excess heat, loud fans, or thermal shutdowns."),
            "Power": ("⚡", "Power delivery, battery, or unexpected shutdowns."),
            "Startup": ("⏻", "Boot failures, restarts, or startup errors."),
            "Performance": ("▤", "Slow response, freezes, or resource issues."),
            "Network": ("⌁", "Wi-Fi, connectivity, or network stability."),
        }
        st.markdown('<div class="pcd-category-grid">', unsafe_allow_html=True)
        for row_start in range(0, len(all_categories), 3):
            row_count = min(3, len(all_categories) - row_start)
            row = (
                st.columns([0.5, 1, 1, 0.5], gap="medium")
                if row_count == 2
                else st.columns(3, gap="medium")
            )
            for index in range(row_start, min(row_start + 3, len(all_categories))):
                category = all_categories[index]
                icon, description = descriptions.get(category, ("◈", "Select this area for symptom checks."))
                column_index = (
                    index - row_start + 1 if row_count == 2 else index - row_start
                )
                with row[column_index]:
                    with card():
                        st.markdown(
                            '<span class="pcd-category-marker" aria-hidden="true"></span>'
                            f'<div class="pcd-category-title"><span class="pcd-category-icon">{icon}</span>{escape(category)}</div>'
                            f'<div class="pcd-category-desc">{escape(description)}</div>'
                            f'<span class="pcd-selection-state {"is-selected" if st.session_state.get(f"category_card_{index}", False) else ""}">'
                            f'{"Selected for assessment" if st.session_state.get(f"category_card_{index}", False) else "Not selected"}</span>',
                            unsafe_allow_html=True,
                        )
                        st.checkbox(
                            "Include in diagnosis",
                            key=f"category_card_{index}",
                            on_change=_on_category_card_change,
                            args=(all_categories,),
                        )
        st.markdown('</div>', unsafe_allow_html=True)
        # Keep the existing multiselect session key as a hidden compatibility
        # input so older saved sessions continue to hydrate correctly.
        st.markdown('<span class="pcd-legacy-category-control"></span>', unsafe_allow_html=True)
        st.multiselect(
            "Problem categories",
            options=all_categories,
            key=CATEGORY_WIDGET_KEY,
            on_change=_on_multiselect_change,
            args=(all_categories,),
            label_visibility="collapsed",
        )
        selected = [
            category for index, category in enumerate(all_categories)
            if st.session_state.get(f"category_card_{index}", False)
        ]
        st.session_state[CATEGORIES_STATE_KEY] = list(selected)

        if selected:
            total_questions = len(selected_symptom_ids(selected))
            pills = " ".join(
                meta_badge_html(
                    f"{cat} ({len(category_symptom_ids(cat))})",
                    tone="accent",
                )
                for cat in selected
            )
            st.markdown(pills, unsafe_allow_html=True)
            st.caption(
                f"{len(selected)} of {len(all_categories)} categories selected "
                f"({total_questions} symptom questions)."
            )
            if len(selected) < len(all_categories):
                unselected = [c for c in all_categories if c not in selected]
                st.info(
                    "Symptoms in unselected categories ("
                    + ", ".join(unselected)
                    + ") remain set to unknown and are never treated as 'No'. "
                    "This may prevent cross-category diagnostic rules from matching."
                )
        else:
            st.info(
                "Select at least one category above to continue to the questions."
            )

        if st.session_state.get("category_validation_error") and not selected:
            st.warning("Please select at least one category before continuing.")

    st.markdown("")

    col_back, _spacer, col_next = st.columns([1.1, 1.7, 1.4])
    with col_back:
        if st.button("Back to Home", key="back_home", use_container_width=True):
            return _BACK

    with col_next:
        st.button(
            "Continue to Questions",
            type="primary",
            key="continue_to_questions",
            use_container_width=True,
            on_click=_continue_from_categories,
        )

    return None


def _render_progress_summary(
    selected_categories: list[str],
    current_index: int,
    current_category: str,
    current_sids: list[str],
    all_sids: list[str],
) -> None:
    """Display section, question count, definite answers, and unknown count."""
    stats = _compute_progress(all_sids)
    total = stats["total"]
    fraction = stats["definite"] / total if total else 0.0

    with card():
        col1, col2, col3, col4 = st.columns(4)
        col1.metric(
            "Current Section",
            f"{current_index + 1} of {len(selected_categories)}",
        )
        col2.metric("Category", current_category)
        col3.metric(
            "Definite (Yes / No)",
            f"{stats['definite']} / {total}",
        )
        col4.metric(
            "Unknown / Unanswered",
            str(stats["unknown_total"]),
        )

        st.progress(
            fraction,
            text=(
                f"Section {current_index + 1} ({current_category}): "
                f"{len(current_sids)} question(s) — "
                f"{stats['definite']} definite Yes/No, "
                f"{stats['unknown_total']} I don't know or unanswered"
            ),
        )


def _render_category_questions(
    selected_categories: list[str],
    symptoms: dict[str, dict],
) -> None:
    """Render Step 2: one category section at a time with selectable tiles."""
    all_sids = selected_symptom_ids(selected_categories)
    if not all_sids:
        st.warning(
            "The selected categories contain no symptoms in the knowledge base."
        )
        st.button(
            "Back to Categories",
            key="back_cats_empty",
            on_click=_go_to_step,
            args=("categories",),
        )
        return

    idx = st.session_state.get(CATEGORY_INDEX_STATE_KEY, 0)
    if not isinstance(idx, int) or idx < 0 or idx >= len(selected_categories):
        idx = 0
        st.session_state[CATEGORY_INDEX_STATE_KEY] = 0

    current_category = selected_categories[idx]
    current_sids = category_symptom_ids(current_category)

    _restore_widget_state(current_sids)

    _render_step_banner(
        "Step 2 of 3 · Symptom Assessment",
        f"{current_category} Symptoms",
        "Select Yes, No, or I don't know for each symptom below. "
        "Unanswered questions remain unknown.",
    )

    if len(selected_categories) > 1:
        jump_cols = st.columns(len(selected_categories) + 1)
        for cat_idx, cat_name in enumerate(selected_categories):
            btn_type = "primary" if cat_idx == idx else "secondary"
            jump_cols[cat_idx].button(
                cat_name,
                key=f"jump_cat_{cat_idx}",
                type=btn_type,
                use_container_width=True,
                on_click=_go_to_step,
                args=("questions", cat_idx),
            )
        jump_cols[-1].button(
            "Review",
            key="jump_review",
            type="secondary",
            use_container_width=True,
            on_click=_go_to_step,
            args=("review",),
        )

    _render_progress_summary(
        selected_categories=selected_categories,
        current_index=idx,
        current_category=current_category,
        current_sids=current_sids,
        all_sids=all_sids,
    )

    for q_num, sid in enumerate(current_sids, start=1):
        symptom = symptoms.get(sid) or {}
        question = symptom.get("question") or sid
        category_label = symptom.get("category") or current_category

        with card():
            st.markdown(
                '<span class="pcd-question-card" aria-hidden="true"></span>'
                '<div class="pcd-question-meta">'
                f'<span>{meta_badge_html(f"Question {q_num} of {len(current_sids)}", tone="neutral")} '
                f'{meta_badge_html(category_label, tone="neutral")}</span>'
                f'{meta_badge_html(sid, tone="accent")}'
                '</div>'
                f'<div class="pcd-question-title">{escape(str(question))}</div>',
                unsafe_allow_html=True,
            )
            st.radio(
                f"{question} ({sid})",
                options=ANSWER_OPTIONS,
                index=None,
                horizontal=True,
                label_visibility="collapsed",
                key=f"{ANSWER_KEY_PREFIX}{sid}",
                on_change=_sync_single_answer,
                args=(sid,),
            )

    _persist_widget_state(current_sids)

    st.markdown("")

    is_first = idx == 0
    is_last = idx == len(selected_categories) - 1

    col_cats, col_prev, col_next = st.columns([1.2, 1.1, 1.3])
    with col_cats:
        st.button(
            "Change Categories",
            key="change_categories",
            use_container_width=True,
            on_click=_go_to_step,
            args=("categories",),
        )

    with col_prev:
        if not is_first:
            st.button(
                "Previous Category",
                key="prev_category",
                use_container_width=True,
                on_click=_go_to_step,
                args=("questions", idx - 1),
            )

    with col_next:
        if not is_last:
            st.button(
                "Next Category",
                type="primary",
                key="next_category",
                use_container_width=True,
                on_click=_go_to_step,
                args=("questions", idx + 1),
            )
        else:
            st.button(
                "Review Answers",
                type="primary",
                key="review_answers",
                use_container_width=True,
                on_click=_go_to_step,
                args=("review",),
            )


def _render_review_step(
    all_categories: list[str],
    selected_categories: list[str],
    symptoms: dict[str, dict],
) -> str | None:
    """Render Step 3: answer summary, edit links, and Analyze My Computer."""
    all_sids = selected_symptom_ids(selected_categories)
    raw_answers = st.session_state.get(RAW_ANSWERS_STATE_KEY) or {}
    stats = _compute_progress(all_sids)

    _render_step_banner(
        "Step 3 of 3 · Review & Submit",
        "Review Your Answers",
        "Verify your responses below before running the rule-based diagnostic "
        "engine. Any unanswered question is treated as \"I don't know\".",
    )

    with card():
        col1, col2, col3 = st.columns(3)
        col1.metric("Selected Categories", str(len(selected_categories)))
        col2.metric("Definite Answers (Yes / No)", str(stats["definite"]))
        col3.metric("Unknown / Unanswered", str(stats["unknown_total"]))

    if len(selected_categories) < len(all_categories):
        unselected = [c for c in all_categories if c not in selected_categories]
        st.info(
            "Unselected categories ("
            + ", ".join(unselected)
            + ") remain unknown and are not treated as 'No'."
        )

    for cat_idx, category in enumerate(selected_categories):
        cat_sids = category_symptom_ids(category)
        with card():
            header_col, edit_col = st.columns([3.2, 0.8])
            header_col.markdown(f"#### {category}")
            edit_col.button(
                "Edit",
                key=f"edit_review_cat_{cat_idx}",
                use_container_width=True,
                on_click=_go_to_step,
                args=("questions", cat_idx),
            )

            for sid in cat_sids:
                symptom = symptoms.get(sid) or {}
                question = str(symptom.get("question") or sid)
                state = normalize_answer_state(raw_answers.get(sid, "unknown"))
                render_evidence_row(sid, question, state)

    st.markdown("")

    col_back, _spacer, col_submit = st.columns([1.2, 1.1, 1.5])
    with col_back:
        st.button(
            "Back to Questions",
            key="back_to_questions",
            use_container_width=True,
            on_click=_go_to_step,
            args=("questions",),
        )

    with col_submit:
        analyze_clicked = st.button(
            "Analyze My Computer",
            type="primary",
            key="analyze_computer",
            use_container_width=True,
        )

    if analyze_clicked:
        canonical = build_answers(selected_categories, raw_answers)
        st.session_state["answers"] = canonical
        return _RESULTS

    return None


def render() -> str | None:
    """Render the questionnaire view.

    Returns ``"results"`` when the user submits ``Analyze My Computer``,
    ``"back"`` when returning to the home page, or ``None`` otherwise.
    """
    st.title("Diagnostic Questionnaire")

    kb_ok, kb_error = validate_knowledge_base()
    if not kb_ok:
        st.warning(kb_error or "Knowledge Base unavailable.")
        if st.button("Back to Home", key="back_no_kb"):
            return _BACK
        return None

    # Ignore any stale questionnaire button events carried through the results
    # page rerun, then resume normal navigation on the following interaction.
    st.session_state.pop("_results_review_navigation", None)

    all_categories = get_categories()
    symptoms = get_symptoms()

    step = st.session_state.get(STEP_STATE_KEY, "categories")
    selected_categories = [
        cat
        for cat in (st.session_state.get(CATEGORIES_STATE_KEY) or [])
        if cat in all_categories
    ]

    if step in {"questions", "review"} and not selected_categories:
        step = "categories"
        st.session_state[STEP_STATE_KEY] = "categories"

    if step == "categories":
        return _render_category_selection(all_categories)

    if step == "questions":
        _render_category_questions(selected_categories, symptoms)
        return None

    return _render_review_step(all_categories, selected_categories, symptoms)
