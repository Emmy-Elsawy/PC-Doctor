% =========================================================
% PC DOCTOR - PROLOG INFERENCE ENGINE
% Role: Person 2
% Uses the structured facts in knowledge_base.pl
% Public interface: diagnose(+Answers, -Results)
% =========================================================

:- use_module(library(pairs)).
:- use_module(library(lists)).

normalize_answers(Answers, Normalized) :-    ( is_list(Answers) ->
        normalize_answer_list(Answers, [], Normalized)
    ;
        Normalized = []
    ).
normalize_answer_list([], _, []).

normalize_answer_list([Term|Rest], Seen, Normalized) :-
    (
        nonvar(Term),
        Term = answer(Id, State),
        valid_symptom_id(Id)
    ->
        (
            memberchk(Id, Seen)
        ->
            normalize_answer_list(Rest, Seen, Normalized)
        ;
            normalize_state(State, CleanState),
            Normalized = [answer(Id, CleanState)|Tail],
            normalize_answer_list(Rest, [Id|Seen], Tail)
        )
    ;
        normalize_answer_list(Rest, Seen, Normalized)
    ).

valid_symptom_id(Id) :-
    atom(Id),
    memberchk(Id, [
        'S01', 'S02', 'S03', 'S04', 'S05',
        'S06', 'S07', 'S08', 'S09', 'S10',
        'S11', 'S12', 'S13', 'S14', 'S15',
        'S16', 'S17', 'S18', 'S19', 'S20',
        'S21', 'S22'
    ]).


normalize_state(State, NormalizedState) :-
    (
        State == yes
    ->
        NormalizedState = yes
    ;
        State == no
    ->
        NormalizedState = no
    ;
        State == unknown
    ->
        NormalizedState = unknown
    ;
        NormalizedState = unknown
    ).

get_answer(SymptomId, Answers, State) :-
    (
        member(answer(SymptomId, FoundState), Answers)
    ->
        State = FoundState
    ;
        State = unknown
    ).

condition_matches(yes(SymptomId), Answers) :-
    get_answer(SymptomId, Answers, yes).

condition_matches(no(SymptomId), Answers) :-
    get_answer(SymptomId, Answers, no).

conditions_match([], _).

conditions_match([Condition|Rest], Answers) :-
    condition_matches(Condition, Answers),
    conditions_match(Rest, Answers).

rule_matches(rule(RuleId, Conditions, CauseId), Answers) :-
    diagnostic_rule(RuleId, Conditions, CauseId),
    conditions_match(Conditions, Answers).
supporting_symptoms([], _, []).


supporting_symptoms([Condition|Rest], Answers, [SymptomId|OtherSymptoms]) :-
    Condition =.. [_Type, SymptomId],
    condition_matches(Condition, Answers),
    supporting_symptoms(Rest, Answers, OtherSymptoms).


find_matching_rules(Answers, Matches) :-
    findall(
        rule(RuleId, Conditions, CauseId),
        (
            diagnostic_rule(RuleId, Conditions, CauseId),
            conditions_match(Conditions, Answers)
        ),
        Matches
    ).


build_diagnosis(rule(RuleId, Conditions, CauseId), Answers,
                result(CauseId, CauseName, [RuleId],
                       SupportingSymptoms, Explanation, RecommendedSolution)) :-

    cause(CauseId, _, CauseName, _, _),

    solution(CauseId, RecommendedSolution),

    rule_reason(RuleId, Explanation),

    supporting_symptoms(Conditions, Answers, SupportingSymptoms).

collect_diagnoses(Answers, Diagnoses) :-
    find_matching_rules(Answers, Matches),
    findall(
        Diagnosis,
        (
            member(Match, Matches),
            build_diagnosis(Match, Answers, Diagnosis)
        ),
        Diagnoses
    ).

sort_diagnoses(Diagnoses, Sorted) :-
    findall(
        CauseId-Diagnosis,
        (
            member(Diagnosis, Diagnoses),
            Diagnosis = result(CauseId, _, _, _, _, _)
        ),
        Pairs
    ),
    keysort(Pairs, SortedPairs),
    findall(Diagnosis, member(_-Diagnosis, SortedPairs), Sorted).

deduplicate_diagnoses(Diagnoses, Deduplicated) :-
    findall(
        CauseId-Diagnosis,
        (
            member(Diagnosis, Diagnoses),
            Diagnosis = result(CauseId, _, _, _, _, _)
        ),
        Pairs
    ),
    keysort(Pairs, SortedPairs),
    group_pairs_by_key(SortedPairs, Groups),
    maplist(merge_diagnosis_group, Groups, Deduplicated).


merge_diagnosis_group(
    CauseId-[First|Rest],
    result(CauseId, CauseName, RuleIds, SupportingSymptoms,
           Explanation, Solution)
) :-
    First = result(CauseId, CauseName, _, _, _, Solution),
    All = [First|Rest],

    findall(
        RuleId,
        (
            member(result(_, _, Ids, _, _, _), All),
            member(RuleId, Ids)
        ),
        AllRuleIds
    ),
    msort(AllRuleIds, RuleIds),

    findall(
        Symptom,
        (
            member(result(_, _, _, Symptoms, _, _), All),
            member(Symptom, Symptoms)
        ),
        AllSymptoms
    ),
    list_to_set(AllSymptoms, SupportingSymptoms),

    findall(
        Text,
        member(result(_, _, _, _, Text, _), All),
        Explanations
    ),
    atomic_list_concat(Explanations, ' ', Explanation).


diagnose(Answers, Results) :-
    normalize_answers(Answers, NormalizedAnswers),
    collect_diagnoses(NormalizedAnswers, Diagnoses),
    deduplicate_diagnoses(Diagnoses, UniqueDiagnoses),
    sort_diagnoses(UniqueDiagnoses, Results).