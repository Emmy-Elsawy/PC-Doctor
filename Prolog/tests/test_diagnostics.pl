:- use_module(library(plunit)).

resolve_diag_file(RelFile, AbsPath) :-
    prolog_load_context(directory, CurrentDir),
    directory_file_path(ParentDir, _, CurrentDir),
    directory_file_path(ParentDir, RelFile, ParentPath),
    (   exists_file(ParentPath)
    ->  AbsPath = ParentPath
    ;   directory_file_path(CurrentDir, RelFile, CurrentPath),
        AbsPath = CurrentPath
    ).

:- resolve_diag_file('knowledge_base.pl', KBPath), consult(KBPath).
:- resolve_diag_file('inference_engine.pl', IEPath), consult(IEPath).

valid_diag_text(Text) :-
    (   atom(Text)
    ;   string(Text)
    ),
    !.

condition_to_answer(Condition, answer(SymptomId, State)) :-
    Condition =.. [State, SymptomId].

:- begin_tests(diagnostics).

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

    valid_diag_text(CauseName),
    RuleIds == ['R01'],
    SupportingSymptoms == ['S01', 'S03', 'S02'],
    valid_diag_text(Explanation),
    valid_diag_text(Solution).

test(no_matching_diagnosis) :-
    findall(
        answer(Id, no),
        symptom(Id, _, _, _),
        Answers
    ),

    diagnose(Answers, Results),

    Results == [].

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
