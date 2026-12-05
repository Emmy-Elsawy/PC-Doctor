"""PC Doctor — Reusable SaaS UI Components.

Owner: Person 5.
Provides modular, consistently styled presentation components used across
the application shell, Home, Questionnaire, and Results views.
"""

from __future__ import annotations

from contextlib import contextmanager
from html import escape

import streamlit as st

from ui import reset_session_state

_CARD_FLAG_HTML = (
    '<span class="pcd-card-flag" aria-hidden="true">&#8203;</span>'
)

_WORKFLOW_STAGES = [
    ("home", "Overview"),
    ("questionnaire", "Diagnosis"),
    ("results", "Results"),
]

_STAGE_DESCRIPTIONS = {
    "home": "Guided workflow overview",
    "questionnaire": "Structured symptom assessment",
    "results": "Rule-based diagnostic report",
}


def _set_theme_mode() -> None:
    """Persist the selected appearance before Streamlit reruns the app."""
    choice = st.session_state.get("theme_selector", "☀️ Light")
    st.session_state["theme_mode"] = "dark" if str(choice).endswith("Dark") else "light"


def answer_badge_html(state: str) -> str:
    """Return a restrained pill badge distinguishing Yes, No, and Unknown."""
    normalized = str(state or "unknown").strip().lower()
    if normalized == "yes":
        return '<span class="pcd-badge pcd-badge-yes">Yes</span>'
    if normalized == "no":
        return '<span class="pcd-badge pcd-badge-no">No</span>'
    return '<span class="pcd-badge pcd-badge-unknown">I don\'t know</span>'


def meta_badge_html(text: str, tone: str = "accent") -> str:
    """Return a clean metadata pill (e.g., Cause ID, Rule ID, Category)."""
    cls = "pcd-badge-accent" if tone == "accent" else "pcd-badge-neutral"
    return f'<span class="pcd-badge {cls}">{escape(str(text))}</span>'


@contextmanager
def card():
    """Render a design-system surface card.

    Wraps ``st.container(border=True)`` and emits a marker element so the
    stylesheet can apply card styling to Streamlit's bordered container
    regardless of the internal testids of the installed version.
    """
    with st.container(border=True):
        st.markdown(_CARD_FLAG_HTML, unsafe_allow_html=True)
        yield


def render_disclaimer(text: str) -> None:
    """Render a restrained disclaimer bar."""
    st.markdown(
        f'<div class="pcd-disclaimer">{escape(text)}</div>',
        unsafe_allow_html=True,
    )


def render_brand_sidebar(current_page: str) -> None:
    """Render the compact SaaS navigation sidebar."""
    stage_keys = [key for key, _ in _WORKFLOW_STAGES]
    active_idx = stage_keys.index(current_page) if current_page in stage_keys else 0

    with st.sidebar:
        st.markdown(
            '<div class="pcd-brand">'
            '<div class="pcd-brand-mark">PCD</div>'
            '<div>'
            '<div class="pcd-brand-name">PC Doctor</div>'
            '<div class="pcd-brand-sub">Computer diagnostics</div>'
            '</div>'
            '</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="pcd-nav-label">Workflow Stages</div>',
            unsafe_allow_html=True,
        )

        nav_html: list[str] = []
        for idx, (_key, label) in enumerate(_WORKFLOW_STAGES):
            if idx == active_idx:
                item_cls = "pcd-nav-item pcd-nav-item-active"
                badge = f"{idx + 1}"
            elif idx < active_idx:
                item_cls = "pcd-nav-item pcd-nav-item-done"
                badge = "Done"
            else:
                item_cls = "pcd-nav-item"
                badge = f"{idx + 1}"
            nav_html.append(
                f'<div class="{item_cls}">'
                f'<span>{escape(label)}</span>'
                f'<span class="pcd-nav-num">{escape(badge)}</span>'
                f'</div>'
            )
        st.markdown("".join(nav_html), unsafe_allow_html=True)

        st.markdown('<div class="pcd-nav-label">Appearance</div>', unsafe_allow_html=True)
        st.session_state.setdefault("theme_mode", "light")
        st.selectbox(
            "Color theme",
            options=["☀️ Light", "🌙 Dark"],
            index=1 if st.session_state.get("theme_mode") == "dark" else 0,
            key="theme_selector",
            on_change=_set_theme_mode,
        )

        selected_cats = st.session_state.get("questionnaire_categories") or []
        raw_answers = st.session_state.get("raw_answers") or {}
        if current_page != "home" and selected_cats:
            definite = sum(
                1 for val in raw_answers.values() if val in {"yes", "no"}
            )
            st.markdown("---")
            st.markdown(
                '<div class="pcd-nav-label">Current Session</div>',
                unsafe_allow_html=True,
            )
            st.caption(
                f"Categories selected: {len(selected_cats)}\n\n"
                f"Definite Yes/No answers: {definite}"
            )

        if current_page != "home":
            st.markdown("---")
            st.button(
                "Reset Session",
                key="sidebar_reset_session",
                use_container_width=True,
                on_click=reset_session_state,
                args=("home",),
            )

        st.markdown(
            '<div class="pcd-disclaimer">'
            "Rule-based expert system. Findings identify possible causes "
            "for inspection, not confirmed hardware failures."
            '</div><div class="pcd-brand-sub" style="margin-top:.7rem">PC Doctor · Guided diagnostics</div>',
            unsafe_allow_html=True,
        )


def render_top_header(current_page: str) -> None:
    """Render a restrained top context bar with responsive stage pills."""
    stage_keys = [key for key, _ in _WORKFLOW_STAGES]
    active_idx = stage_keys.index(current_page) if current_page in stage_keys else 0
    active_label = _WORKFLOW_STAGES[active_idx][1]
    subtitle = _STAGE_DESCRIPTIONS.get(current_page, "PC Doctor")

    st.markdown(
        '<div class="pcd-topbar">'
        '<div class="pcd-topbar-context">'
        f'<span class="pcd-topbar-title">PC Doctor · {escape(active_label)}</span>'
        f'<span class="pcd-topbar-sub">{escape(subtitle)}</span>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )

def render_evidence_row(symptom_id: str, question: str, state: str) -> None:
    """Render one supporting symptom or review row with a distinct answer pill."""
    badge = answer_badge_html(state)
    st.markdown(
        '<div class="pcd-evidence-row">'
        '<div class="pcd-evidence-text">'
        f'<span class="pcd-evidence-id">{escape(symptom_id)}</span>'
        f'{escape(question)}'
        '</div>'
        f'<div>{badge}</div>'
        '</div>',
        unsafe_allow_html=True,
    )


def render_solution_panel(solution_text: str) -> None:
    """Render the recommended solution in a distinct callout panel."""
    formatted = escape(solution_text).replace("\n", "<br>")
    st.markdown(
        '<div class="pcd-solution-panel">'
        '<div class="pcd-solution-heading">Recommended Next Step</div>'
        f'<div class="pcd-solution-body">{formatted}</div>'
        '</div>',
        unsafe_allow_html=True,
    )
