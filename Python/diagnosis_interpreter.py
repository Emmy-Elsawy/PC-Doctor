"""
PC Doctor - Diagnosis Interpreter
Owner: Person 5

Provides:
- explain(): Per-diagnosis explanation.
- interpret(): Overall decision-support analysis.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

import knowledge_base as kb



def _get_rule_index() -> dict[str, dict]:
    """
    Build a lookup dictionary using Rule IDs.
    """

    rules = getattr(kb, "RULES", [])

    return {
        rule["id"]: rule
        for rule in rules
        if isinstance(rule, dict) and "id" in rule
    }
    
    

def _get_symptom_index() -> dict[str , dict] :
    
    """
    Return the symptom dictionary from the knowledge base.
    """
    
    symptoms = getattr(kb , "SYMPTOMS" , {})
    
    if not isinstance(symptoms , Mapping):
        return{}
    
    return dict(symptoms)


def _normalize_ids(value: Any) -> list[str]:
    """
    Normalize an ID or a collection of IDs into a list.
    """
    if isinstance(value, str):
        return [value] if value else []

    if isinstance(value, (list, tuple, set)):
        return [
            str(item)
            for item in value
            if item is not None and str(item)
        ]

    return []



def explain(diagnosis: dict) -> str:
    """
    Generate a grounded explanation for one diagnosis.

    Uses matched rules, supporting symptoms,
    and reasoning stored in the knowledge base.
    """

    if not isinstance(diagnosis, Mapping) or not diagnosis:
        return "Unable to explain the provided diagnosis."

    cause_name = (
        diagnosis.get("cause_name")
        or diagnosis.get("cause_id")
        or "Unspecified cause"
    )

    matched_rule_ids = _normalize_ids(
        diagnosis.get("matched_rule_ids", [])
    )

    supporting_symptoms = _normalize_ids(
        diagnosis.get("supporting_symptoms", [])
    )

    rules = _get_rule_index()
    symptoms = _get_symptom_index()

    explanation_parts = [
        f"Possible cause: {cause_name}."
    ]

    # 1. Report matched rules.
    if matched_rule_ids:
        rule_text = ", ".join(matched_rule_ids)
        explanation_parts.append(
            f"Matched rule(s): {rule_text}."
        )

    # 2. Extract expected answer states from matched rules.
    condition_states: dict[str, set[str]] = {}

    for rule_id in matched_rule_ids:
        rule = rules.get(rule_id, {})

        for condition in rule.get("conditions", []):
            if not isinstance(condition, (tuple, list)):
                continue

            if len(condition) != 2:
                continue

            state, symptom_id = condition

            if state not in {"yes", "no"}:
                continue

            condition_states.setdefault(
                str(symptom_id), set()
            ).add(state)

    # 3. Describe supporting symptoms.
    if supporting_symptoms:
        evidence_lines = []

        for symptom_id in supporting_symptoms:
            symptom = symptoms.get(symptom_id, {})
            question = symptom.get("question", "")

            states = condition_states.get(symptom_id, set())

            state_text = (
                f" (answered {next(iter(states))})"
                if len(states) == 1
                else ""
            )

            description = (
                f"{symptom_id} — {question}"
                if question
                else symptom_id
            )

            evidence_lines.append(
                f"- {description}{state_text}"
            )

        explanation_parts.append(
            "Supporting evidence:\n"
            + "\n".join(evidence_lines)
        )

    # 4. Include reasoning from the matched rules.
    reasoning_lines = []

    for rule_id in matched_rule_ids:
        rule = rules.get(rule_id, {})
        reasoning = rule.get("reasoning", "")

        if isinstance(reasoning, str) and reasoning.strip():
            reasoning_lines.append(
                f"- {rule_id}: {reasoning.strip()}"
            )

    if reasoning_lines:
        explanation_parts.append(
            "Reasoning:\n"
            + "\n".join(reasoning_lines)
        )
    return "\n\n".join(explanation_parts)


def _normalize_answer(value: Any) -> str:
    """
    Normalize an answer to the canonical answer states.
    """

    if isinstance(value, str):
        value = value.lower().strip()

        if value in {"yes", "no", "unknown"}:
            return value

    return "unknown"


def _get_cause_categories(cause_id: str) -> set[str]:
    """
    Get normalized categories associated with a cause.
    Supports labels such as 'Overheating/Performance'.
    """

    causes = getattr(kb, "CAUSES", {})

    if not isinstance(causes, Mapping):
        return set()

    cause = causes.get(cause_id, {})

    if not isinstance(cause, Mapping):
        return set()

    category = cause.get("category", [])

    if isinstance(category, str):
        categories = category.split("/")
    elif isinstance(category, (list, tuple, set)):
        categories = list(category)
    else:
        categories = []

    return {
        str(item).strip().casefold()
        for item in categories
        if str(item).strip()
    }


def _get_rule_condition_map(rule_id: str) -> dict[str, str]:
    """
    Return the required answer for each symptom in a rule.
    """

    rules = _get_rule_index()
    rule = rules.get(rule_id, {})

    conditions_map = {}

    for condition in rule.get("conditions", []):
        if not isinstance(condition, (tuple, list)):
            continue

        if len(condition) != 2:
            continue

        state, symptom_id = condition

        if state in {"yes", "no"}:
            conditions_map[str(symptom_id)] = state

    return conditions_map


def _format_evidence(
    symptom_id: str,
    answers: Mapping
) -> str:
    """
    Convert one supporting symptom into readable evidence.
    """

    symptoms = _get_symptom_index()
    symptom = symptoms.get(symptom_id, {})

    question = symptom.get("question", symptom_id)
    answer = _normalize_answer(answers.get(symptom_id, "unknown"))

    return f"{symptom_id}: {question} (answered {answer})"



def _build_evidence_caveats(answers: Mapping) -> list[str]:
    """
    Identify unanswered symptoms that leave rule conditions unresolved.

    This does not create or predict additional diagnoses.
    """

    rules = _get_rule_index()
    unresolved_by_rule = {}

    for rule_id, rule in rules.items():
        unresolved = []
        contradicted = False

        for condition in rule.get("conditions", []):
            if not isinstance(condition, (tuple, list)):
                continue

            if len(condition) != 2:
                continue

            required_state, symptom_id = condition
            actual_state = _normalize_answer(
                answers.get(symptom_id, "unknown")
            )

            if actual_state == "unknown":
                unresolved.append(symptom_id)

            elif actual_state != required_state:
                contradicted = True
                break

        if unresolved and not contradicted:
            unresolved_by_rule[rule_id] = unresolved

    if not unresolved_by_rule:
        return []

    # Group unresolved rules by symptom.
    symptom_rules = {}

    for rule_id, symptom_ids in unresolved_by_rule.items():
        for symptom_id in symptom_ids:
            symptom_rules.setdefault(symptom_id, []).append(rule_id)

    details = []

    for symptom_id in sorted(symptom_rules):
        rule_ids = sorted(symptom_rules[symptom_id])

        details.append(
            f"{symptom_id} affects unresolved conditions "
            f"in {', '.join(rule_ids)}"
        )

    return [
        "Some unanswered or unknown symptoms may limit "
        "the diagnostic evaluation: "
        + "; ".join(details)
        + ". These unresolved rules are not additional diagnoses."
    ]


def _detect_relationships(
    diagnoses: list[dict],
    answers: Mapping
) -> list[dict]:
    """
    Detect relationships between diagnoses using
    actual matched rules, supporting symptoms and cause metadata.
    """

    relationships = []
    rules = _get_rule_index()

    for i, first in enumerate(diagnoses):

        first_id = str(first.get("cause_id", ""))
        first_evidence = set(
            _normalize_ids(first.get("supporting_symptoms", []))
        )

        first_rules = _normalize_ids(
            first.get("matched_rule_ids", [])
        )

        for second in diagnoses[i + 1:]:

            second_id = str(second.get("cause_id", ""))

            if not first_id or not second_id or first_id == second_id:
                continue

            second_evidence = set(
                _normalize_ids(second.get("supporting_symptoms", []))
            )

            second_rules = _normalize_ids(
                second.get("matched_rule_ids", [])
            )

            cause_ids = sorted([first_id, second_id])

            # 1. Shared Evidence
            shared = sorted(first_evidence & second_evidence)

            shared = [
                symptom_id
                for symptom_id in shared
                if _normalize_answer(
                    answers.get(symptom_id, "unknown")
                ) in {"yes", "no"}
            ]

            if shared:
                evidence = [
                    _format_evidence(symptom_id, answers)
                    for symptom_id in shared
                ]

                relationships.append({
                    "type": "shared_evidence",
                    "cause_ids": cause_ids,
                    "explanation": (
                        f"{first_id} and {second_id} share "
                        f"supporting evidence: "
                        + "; ".join(evidence)
                    )
                })

            # 2. Same Category
            first_categories = _get_cause_categories(first_id)
            second_categories = _get_cause_categories(second_id)

            common_categories = sorted(
                first_categories & second_categories
            )

            if common_categories and first_rules and second_rules:
                category_text = ", ".join(
                    category.title()
                    for category in common_categories
                )

                relationships.append({
                    "type": "same_category",
                    "cause_ids": cause_ids,
                    "explanation": (
                        f"{first_id} via {', '.join(first_rules)} and "
                        f"{second_id} via {', '.join(second_rules)} "
                        f"share the category: {category_text}."
                    )
                })

            # 3. Alternative Rules
            for first_rule_id in first_rules:
                first_conditions = _get_rule_condition_map(
                    first_rule_id
                )

                for second_rule_id in second_rules:
                    second_conditions = _get_rule_condition_map(
                        second_rule_id
                    )

                    conflicting_symptoms = sorted(
                        symptom_id
                        for symptom_id in (
                            first_conditions.keys()
                            & second_conditions.keys()
                        )
                        if first_conditions[symptom_id]
                        != second_conditions[symptom_id]
                    )

                    if not conflicting_symptoms:
                        continue

                    conflicts = []

                    for symptom_id in conflicting_symptoms:
                        actual = _normalize_answer(
                            answers.get(symptom_id, "unknown")
                        )

                        conflicts.append(
                            f"{symptom_id}: "
                            f"{first_rule_id} requires "
                            f"{first_conditions[symptom_id]}, "
                            f"while {second_rule_id} requires "
                            f"{second_conditions[symptom_id]} "
                            f"(provided answer: {actual})"
                        )

                    relationships.append({
                        "type": "alternative_rules",
                        "cause_ids": cause_ids,
                        "explanation": (
                            "These findings are associated with "
                            "mutually exclusive rule conditions. "
                            "They should be treated as alternatives, "
                            "not simultaneous conclusions: "
                            + "; ".join(conflicts)
                        )
                    })

    return relationships


def interpret(
    diagnoses: list[dict],
    answers: dict
) -> dict:
    """
    Generate structured decision-support interpretation.
    """

    if not isinstance(answers, Mapping):
        answers = {}

    if not isinstance(diagnoses, (list, tuple)):
        diagnoses = []

    valid_diagnoses = [
        diagnosis
        for diagnosis in diagnoses
        if isinstance(diagnosis, Mapping)
    ]

    per_cause = []

    for diagnosis in valid_diagnoses:

        cause_id = str(diagnosis.get("cause_id", ""))

        rule_ids = _normalize_ids(
            diagnosis.get("matched_rule_ids", [])
        )

        supporting_symptoms = _normalize_ids(
            diagnosis.get("supporting_symptoms", [])
        )

        # Generate the individual justification.
        justification = explain(diagnosis)

        # Collect readable supporting evidence.
        key_evidence = [
            _format_evidence(symptom_id, answers)
            for symptom_id in supporting_symptoms
            if _normalize_answer(
                answers.get(symptom_id, "unknown")
            ) in {"yes", "no"}
        ]

        caveats = []

        if rule_ids:
            caveats.append(
                f"Rule(s) {', '.join(rule_ids)} indicate a possible cause, "
                "not a confirmed hardware failure."
            )
        else:
            caveats.append(
                "No matched rule IDs were provided; "
                "this result cannot be verified against a diagnostic rule."
            )

        # Add rule-specific limitations.
        for rule_id in rule_ids:

            if rule_id in {"R08", "R17", "R18"}:
                caveats.append(
                    f"{rule_id} relies on a single symptom, "
                    "so the diagnosis has limited supporting evidence."
                )

            if rule_id == "R04":
                caveats.append(
                    "R04 indicates possible thermal shutdown risk; "
                    "it does not prove hardware failure."
                )

        per_cause.append({
            "cause_id": cause_id,
            "justification": justification,
            "key_evidence": key_evidence,
            "caveats": caveats
        })

    # Overall summary.
    count = len(per_cause)

    if count == 0:
        summary = (
            "No possible cause was identified from the provided "
            "answers. More information may be needed."
        )

    elif count == 1:
        summary = (
            "The system identified one possible cause. "
            "Review the supporting evidence and recommended solution."
        )

    else:
        summary = (
            f"The system identified {count} possible causes. "
            "Review each explanation and the supporting evidence."
        )

    return {
        "summary": summary,
        "per_cause": per_cause,
        "relationships": _detect_relationships(
        valid_diagnoses,
        answers
        ),
        "evidence_caveats": _build_evidence_caveats(answers)
    }

