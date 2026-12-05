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
    with card():
        st.markdown(
            '<span class="pcd-eyebrow">Rule-Based Diagnostic System</span>',
            unsafe_allow_html=True,
        )
        st.title("PC Doctor")
        st.caption("Computer Troubleshooting Expert System")

        st.markdown(
            '<div class="pcd-hero-headline">'
            "Identify likely causes behind hardware, startup, power, "
            "performance, and network symptoms with transparent rule reasoning."
            "</div>"
            '<p class="pcd-hero-copy">'
            "Answer a structured set of symptom questions tailored to the "
            "areas you select. PC Doctor evaluates expert-defined diagnostic "
            "rules and produces a clear report showing possible causes, "
            "supporting evidence, and practical next steps."
            "</p>",
            unsafe_allow_html=True,
        )

        st.markdown("")
        cta_col, _ = st.columns([1.4, 2.6])
        with cta_col:
            start_clicked = st.button(
                "Start Diagnosis",
                type="primary",
                use_container_width=True,
                key="start_diagnosis",
            )

    st.markdown("")
    st.markdown("### How Diagnostic Evaluation Works")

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
