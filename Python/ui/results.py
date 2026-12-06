"""PC Doctor — Streamlit Diagnostic Results Report.

Owner: Person 5.

Renders a structured diagnostic report from ``inference_engine.diagnose()``
and ``diagnosis_interpreter.interpret()``:
- Overall summary card (never shows confidence percentages)
- Per-cause diagnostic cards (name, ID, matched rule IDs, supporting evidence
  with Yes/No distinction, explanation, justification, and solution panel)
- Cross-finding relationship analysis (shared_evidence, alternative_rules,
  same_category)
- Calm evidence caveats section
- Deliberately designed empty-result and error states
"""

from __future__ import annotations

from collections.abc import Mapping
from html import escape

import streamlit as st

import knowledge_base as kb
from ui import reset_session_state
from ui.components import (
    card,
    meta_badge_html,
    render_disclaimer,
    render_evidence_row,
    render_solution_panel,
)

_RELATIONSHIP_META = {
    "shared_evidence": {
        "title": "Shared Evidence",
        "context": (
            "Multiple possible causes rely on overlapping symptom answers."
        ),
    },
    "alternative_rules": {
        "title": "Alternative Rules",
        "context": (
            "These findings come from mutually exclusive rule conditions "
            "and represent alternatives rather than confirmed simultaneous "
            "faults."
        ),
    },
    "same_category": {
        "title": "Same Category",
        "context": (
            "Multiple possible causes belong to the same symptom category."
        ),
    },
}


def _kb_table(name: str) -> dict:
    value = getattr(kb, name, None)
    return dict(value) if isinstance(value, Mapping) else {}


def _markdown_block(text: object) -> str:
    """Format multi-line plain text cleanly for Markdown rendering."""
    if not isinstance(text, str) or not text.strip():
        return ""
    return text.strip().replace("\n", "  \n")


def _normalize_answer(value: object) -> str:
    if isinstance(value, str):
        lowered = value.strip().lower()
        if lowered in {"yes", "no", "unknown"}:
            return lowered
    return "unknown"


def _per_cause_index(interpretation: Mapping) -> dict[str, dict]:
    """Index ``interpretation['per_cause']`` by ``cause_id``."""
    indexed: dict[str, dict] = {}
    per_cause = interpretation.get("per_cause")
    if not isinstance(per_cause, list):
        return indexed

    for item in per_cause:
        if not isinstance(item, Mapping):
            continue
        cid = str(item.get("cause_id") or "").strip()
        if cid:
            indexed[cid] = dict(item)
    return indexed


def _render_summary(diagnoses: list[dict], interpretation: Mapping) -> None:
    count = len(diagnoses)
    summary = interpretation.get("summary")
    if not isinstance(summary, str) or not summary.strip():
        summary = (
            "No possible cause was identified from the provided answers."
            if count == 0
            else f"The system identified {count} possible cause(s)."
        )

    status_badge = (
        meta_badge_html(
            f"{count} Possible {'Cause' if count == 1 else 'Causes'} Identified",
            tone="accent",
        )
        if count
        else meta_badge_html("No Matching Rule", tone="neutral")
    )

    with card():
        st.markdown(
            f"{status_badge} {meta_badge_html('Rule-Based Evaluation', tone='neutral')}",
            unsafe_allow_html=True,
        )
        st.markdown("### Diagnostic Summary")
        st.markdown(_markdown_block(summary))

        if count:
            noun = "cause" if count == 1 else "causes"
            st.caption(
                f"{count} possible {noun} identified. Findings are based on "
                "expert-defined rules and represent possibilities for "
                "investigation, not confirmed hardware failures."
            )

        render_disclaimer(
            "PC Doctor provides possible causes based on expert-defined "
            "rules. It does not replace professional hardware inspection."
        )


def _render_supporting_evidence(
    supporting_symptoms: list,
    answers: Mapping,
) -> None:
    """Render supporting symptoms using KB questions and Yes/No pills."""
    symptoms_table = _kb_table("SYMPTOMS")
    st.markdown("**Supporting Symptom Evidence**")

    displayed = 0
    for raw_sid in supporting_symptoms:
        sid = str(raw_sid or "").strip()
        if not sid:
            continue

        actual_state = _normalize_answer(answers.get(sid, "unknown"))
        if actual_state not in {"yes", "no"}:
            continue

        symptom_entry = symptoms_table.get(sid)
        question = (
            symptom_entry.get("question")
            if isinstance(symptom_entry, Mapping)
            else None
        ) or sid
        render_evidence_row(sid, str(question), actual_state)
        displayed += 1

    if displayed == 0:
        st.caption("No confirmed Yes/No supporting symptoms recorded.")


def _render_diagnosis_cards(
    diagnoses: list[dict],
    interpretation: Mapping,
    answers: Mapping,
) -> None:
    st.markdown("")
    st.subheader("Possible Causes")
    per_cause_map = _per_cause_index(interpretation)

    for index, diagnosis in enumerate(diagnoses, start=1):
        cause_id = str(diagnosis.get("cause_id") or "—")
        cause_name = str(diagnosis.get("cause_name") or cause_id)
        rule_ids = [
            str(rid)
            for rid in (diagnosis.get("matched_rule_ids") or [])
            if rid
        ]
        supporting = diagnosis.get("supporting_symptoms") or []
        explanation = _markdown_block(diagnosis.get("explanation") or "")
        solution_text = str(
            diagnosis.get("recommended_solution") or "No solution provided."
        )
        per_cause_item = per_cause_map.get(cause_id, {})

        rule_pills = " ".join(
            meta_badge_html(f"Rule {rid}", tone="neutral")
            for rid in rule_ids
        ) or meta_badge_html("No Rule ID", tone="neutral")

        with card():
            st.markdown(
                f"{meta_badge_html(f'Cause {cause_id}', tone='accent')} "
                f"{rule_pills}",
                unsafe_allow_html=True,
            )
            st.markdown(f"### {index}. {cause_name}")

            _render_supporting_evidence(supporting, answers)

            st.markdown("**Explanation & Rule Reasoning**")
            st.markdown(explanation or "No rule explanation provided.")

            justification = _markdown_block(
                per_cause_item.get("justification") or ""
            )
            if justification and justification != explanation:
                st.markdown("**Decision-Support Justification**")
                st.markdown(justification)

            cause_caveats = per_cause_item.get("caveats") or []
            if isinstance(cause_caveats, list) and cause_caveats:
                st.markdown("**Finding Notes**")
                for note in cause_caveats:
                    if isinstance(note, str) and note.strip():
                        st.markdown(f"- {note.strip()}")

            render_solution_panel(solution_text)
            st.caption(
                "Recommended steps are guidance and are not guaranteed to "
                "resolve every issue. For suspected hardware faults, seek "
                "professional hardware inspection."
            )


def _render_relationships(interpretation: Mapping) -> None:
    relationships = interpretation.get("relationships")
    if not isinstance(relationships, list) or not relationships:
        return

    st.markdown("")
    st.subheader("Relationships Between Findings")

    for rel in relationships:
        if not isinstance(rel, Mapping):
            continue

        rel_type = str(rel.get("type") or "relationship")
        meta = _RELATIONSHIP_META.get(rel_type)
        title = (
            meta["title"]
            if meta
            else rel_type.replace("_", " ").title()
        )
        context = meta["context"] if meta else ""

        cause_pills = " ".join(
            meta_badge_html(str(cid), tone="accent")
            for cid in (rel.get("cause_ids") or [])
            if cid
        )

        with card():
            st.markdown(
                f"{meta_badge_html(title, tone='neutral')} {cause_pills}",
                unsafe_allow_html=True,
            )
            st.markdown(f"**{title}**")
            if context:
                st.caption(context)
            explanation = _markdown_block(rel.get("explanation") or "")
            if explanation:
                st.markdown(explanation)


def _render_evidence_caveats(interpretation: Mapping) -> None:
    caveats = interpretation.get("evidence_caveats")
    if not isinstance(caveats, list) or not caveats:
        return

    st.markdown("")
    st.subheader("Evidence Caveats")
    with card():
        st.markdown(
            '<div class="pcd-caveat-panel">'
            "<strong>Unresolved Conditions from Unknown Answers</strong><br>"
            "Some symptoms were answered as \"I don't know\" or left "
            "unanswered. Providing definite Yes or No answers may allow "
            "additional diagnostic rules to evaluate."
            "</div>",
            unsafe_allow_html=True,
        )
        for caveat in caveats:
            if isinstance(caveat, str) and caveat.strip():
                st.markdown(f"- {caveat.strip()}")


def _render_empty_state(interpretation: Mapping) -> None:
    st.markdown("")
    with card():
        st.markdown(
            meta_badge_html("No Match Found", tone="neutral"),
            unsafe_allow_html=True,
        )
        st.subheader("Not enough information to identify a possible cause")
        st.markdown(
            "The diagnostic rules did not match any cause for the current "
            "combination of answers. This does not confirm your computer is "
            "fault-free — it indicates that existing rules need more specific "
            "symptom evidence."
        )
        st.markdown(
            "**Suggested next steps:**\n"
            "- Use **Review Answers** to revisit symptoms marked \"I don't know\" "
            "or include additional problem categories.\n"
            "- Use **Start New Diagnosis** to begin a fresh assessment."
        )

def _go_to_review() -> None:
    st.session_state["questionnaire_step"] = "review"
    st.session_state["page"] = "questionnaire"
    st.session_state["_results_review_navigation"] = True


def _render_navigation() -> None:
    st.markdown("")
    col_edit, col_new = st.columns(2)

    with col_edit:
        st.button(
            "Review Answers",
            key="edit_answers",
            use_container_width=True,
            on_click=_go_to_review,
        )

    with col_new:
        st.button(
            "Start New Diagnosis",
            type="primary",
            key="new_diagnosis",
            use_container_width=True,
            on_click=reset_session_state,
            args=("home",),
        )


def _render_diagnostic_overview(
    diagnoses: list[dict], answers: Mapping, interpretation: Mapping
) -> None:
    """Keep assessment metadata and rule references in a compact side panel."""
    categories = st.session_state.get("questionnaire_categories") or []
    definite = sum(1 for value in answers.values() if _normalize_answer(value) in {"yes", "no"})
    unknown = max(len(_kb_table("SYMPTOMS")) - definite, 0)
    rule_ids = sorted(
        {
            str(rule_id)
            for diagnosis in diagnoses
            for rule_id in (diagnosis.get("matched_rule_ids") or [])
            if rule_id
        }
    )

    with card():
        st.markdown("#### Diagnostic Overview")
        st.markdown("**Categories assessed**")
        st.caption(", ".join(str(category) for category in categories) or "No category details recorded")
        st.metric("Yes / No answers", definite)
        st.metric("Unknown / unanswered", unknown)
        st.markdown("**Matched rules**")
        if rule_ids:
            st.markdown(
                " ".join(meta_badge_html(f"Rule {rule_id}", "neutral") for rule_id in rule_ids),
                unsafe_allow_html=True,
            )
        else:
            st.caption("No rules matched this answer set.")
        caveat_count = len(interpretation.get("evidence_caveats") or [])
        if caveat_count:
            st.caption(f"{caveat_count} evidence note(s) need review.")

def render() -> None:
    """Render the results view from session-state diagnosis output."""
    st.title("Diagnostic Results")
    st.caption("Possible causes based on your reported symptoms and the rules that matched. Findings are not confirmed hardware failures.")

    raw_diagnoses = st.session_state.get("diagnoses")
    diagnoses = (
        [dict(d) for d in raw_diagnoses if isinstance(d, Mapping)]
        if isinstance(raw_diagnoses, list)
        else []
    )
    raw_interp = st.session_state.get("interpretation")
    interpretation = dict(raw_interp) if isinstance(raw_interp, Mapping) else {}
    raw_answers = st.session_state.get("answers")
    answers = dict(raw_answers) if isinstance(raw_answers, Mapping) else {}
    error = st.session_state.get("diagnosis_error")

    if error:
        with card():
            st.error(
                f"The diagnostic engine could not complete the analysis: {error}"
            )
            st.info(
                "Your questionnaire answers have been preserved. You can review "
                "them or start a new diagnosis below."
            )
        _render_navigation()
        return

    main_col, side_col = st.columns([1.8, 1], gap="large")
    with main_col:
        _render_summary(diagnoses, interpretation)

        if diagnoses:
            _render_diagnosis_cards(diagnoses, interpretation, answers)
            _render_relationships(interpretation)
        else:
            _render_empty_state(interpretation)

    with side_col:
        _render_diagnostic_overview(diagnoses, answers, interpretation)
        _render_evidence_caveats(interpretation)

    _render_navigation()
