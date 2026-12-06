
:- use_module(library(plunit)).

:- consult('knowledge_base.pl').
:- consult('inference_engine.pl').

:- begin_tests(diagnostics).

% Convert rule conditions into test answers
condition_to_answer(Condition, answer(SymptomId, State)) :-
    Condition =.. [State, SymptomId].

% Test 1: All 20 diagnostic rules
test(all_diagnostic_rules) :-
    forall(
        diagnostic_rule(RuleId, Conditions, CauseId),
        (
            maplist(condition_to_answer, Conditions, Answers),

            diagnose(Answers, Results),

            member(
                result(CauseId, _, RuleIds, _, _, _),
                Results
            ),

            memberchk(RuleId, RuleIds)
        )
    ).

% Test 2: Check diagnosis result structure
test(diagnosis_result_structure) :-
    diagnose(
        [
            answer('S01', yes),
            answer('S02', no),
            answer('S03', yes)
        ],
        Results
    ),

    member(
        result('C01', CauseName, RuleIds,
               SupportingSymptoms, Explanation, Solution),
        Results
    ),

    string(CauseName),
    RuleIds == ['R01'],
    SupportingSymptoms == ['S01', 'S03'],
    string(Explanation),
    string(Solution).

% Test 3: Check no matching diagnosis
test(no_matching_diagnosis) :-
    findall(
        answer(Id, no),
        symptom(Id, _, _, _),
        Answers
    ),

    diagnose(Answers, Results),

    Results == [].

% Test 4: Unknown must not match yes conditions
test(unknown_answer) :-
    diagnose(
        [
            answer('S01', yes),
            answer('S02', unknown),
            answer('S03', yes)
        ],
        Results
    ),

    \+ member(
        result('C02', _, _, _, _, _),
        Results
    ).

% Test 5: Invalid symptom IDs are ignored
test(invalid_symptom_id) :-
    diagnose(
        [
            answer('INVALID', yes),
            answer('S01', yes),
            answer('S02', no),
            answer('S03', yes)
        ],
        Results
    ),

    member(
        result('C01', _, _, _, _, _),
        Results
    ).

:- end_tests(diagnostics).

