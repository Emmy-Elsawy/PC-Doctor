"""PC Doctor — Streamlit Home page.

Owner: Person 5.
"""

from __future__ import annotations

import streamlit as st

from ui.components import card, render_disclaimer


def render() -> bool:
    """Render the PC Doctor product landing view.

    Returns ``True`` when the user clicks ``Start Diagnosis``.
    """
    st.title("PC Doctor")
    st.caption("Computer Troubleshooting Expert System")
    hero_left, hero_right = st.columns([1.65, 1], gap="large", vertical_alignment="center")
    with hero_left:
        st.markdown('<span class="pcd-eyebrow">Rule-Based Diagnostic System</span>', unsafe_allow_html=True)
        st.markdown(
            '<div class="pcd-hero-headline">Understand What\'s Wrong With Your Computer.</div>'
            '<p class="pcd-hero-copy">PC Doctor evaluates reported symptoms, explains possible causes, '
            'and suggests practical next steps. Choose the areas that concern you, then review the '
            'evidence behind every finding.</p>',
            unsafe_allow_html=True,
        )
        start_clicked = st.button(
            "Start Diagnosis", type="primary", use_container_width=False, key="start_diagnosis"
        )
        st.markdown(
            '<div class="pcd-hero-stats"><span><strong>Guided</strong> diagnostic workflow</span>'
            '<span>Answers remain editable until review</span></div>',
            unsafe_allow_html=True,
        )
    with hero_right:
        st.markdown(
            '<div class="pcd-hero-overview"><div class="pcd-overview-title">A transparent diagnostic process</div>'
            '<div class="pcd-overview-grid">'
            '<div class="pcd-overview-item"><div class="pcd-overview-value">5</div><div class="pcd-overview-label">Problem categories</div></div>'
            '<div class="pcd-overview-item"><div class="pcd-overview-value">22</div><div class="pcd-overview-label">Symptom checks</div></div>'
            '<div class="pcd-overview-item"><div class="pcd-overview-value">Rules</div><div class="pcd-overview-label">Explicit, traceable reasoning</div></div>'
            '<div class="pcd-overview-item"><div class="pcd-overview-value">Evidence</div><div class="pcd-overview-label">Possible causes linked to your answers</div></div>'
            '</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("")
    st.markdown("### A clear path from symptoms to next steps")

    col1, col2, col3 = st.columns(3)

    with col1:
        with card():
            st.markdown(
                '<div class="pcd-step-num">01</div>'
                '<div class="pcd-step-title">Select categories</div>'
                '<p class="pcd-step-desc">'
                "Choose one or more problem areas, or include all categories "
                "for cross-category symptom coverage."
                "</p>",
                unsafe_allow_html=True,
            )

    with col2:
        with card():
            st.markdown(
                '<div class="pcd-step-num">02</div>'
                '<div class="pcd-step-title">Answer symptom questions</div>'
                '<p class="pcd-step-desc">'
                "Respond with Yes, No, or I don't know across each section, "
                "then review your entries before submission."
                "</p>",
                unsafe_allow_html=True,
            )

    with col3:
        with card():
            st.markdown(
                '<div class="pcd-step-num">03</div>'
                '<div class="pcd-step-title">Review findings</div>'
                '<p class="pcd-step-desc">'
                "Inspect possible causes, matched rule IDs, supporting symptom "
                "evidence, and recommended solutions."
                "</p>",
                unsafe_allow_html=True,
            )

    render_disclaimer(
        "PC Doctor provides possible causes based on expert-defined rules. "
        "It does not replace professional hardware inspection."
    )

    return start_clicked
