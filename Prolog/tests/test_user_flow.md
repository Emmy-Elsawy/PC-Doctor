:- use_module(library(plunit)).

resolve_qf_file(RelFile, AbsPath) :-
    prolog_load_context(directory, CurrentDir),
    directory_file_path(ParentDir, _, CurrentDir),
    directory_file_path(ParentDir, RelFile, ParentPath),
    (   exists_file(ParentPath)
    ->  AbsPath = ParentPath
    ;   directory_file_path(CurrentDir, RelFile, CurrentPath),
        AbsPath = CurrentPath
    ).

:- resolve_qf_file('knowledge_base.pl', KBPath), consult(KBPath).
:- resolve_qf_file('inference_engine.pl', IEPath), consult(IEPath).
:- resolve_qf_file('question_flow.pl', QFPath), consult(QFPath).

valid_qf_text(Text) :-
    (   atom(Text)
    ;   string(Text)
    ),
    !.

:- begin_tests(pc_doctor).

test(symptoms_are_available) :-
    findall(Id, symptom(Id, _, _, _), Symptoms),
    length(Symptoms, 22).

test(accept_yes) :-
    normalize_answer_input("yes", yes).

test(accept_no) :-
    normalize_answer_input("no", no).

test(accept_unknown) :-
    normalize_answer_input("unknown", unknown).

test(accept_short_yes) :-
    normalize_answer_input("y", yes).

test(accept_short_no) :-
    normalize_answer_input("n", no).

test(reject_invalid_input, [fail]) :-
    normalize_answer_input("hello", _).

test(diagnose_dust_blocked_ventilation) :-
    diagnose(
        [
            answer('S01', yes),
            answer('S02', no),
            answer('S03', yes)
        ],
        Results
    ),
    member(
        result('C01', _, ['R01'], _, _, _),
        Results
    ).

test(diagnose_cooling_fan) :-
    diagnose(
        [
            answer('S01', yes),
            answer('S02', yes),
            answer('S03', yes)
        ],
        Results
    ),
    member(
        result('C02', _, ['R02'], _, _, _),
        Results
    ).

test(diagnose_charger_problem) :-
    diagnose(
        [
            answer('S07', yes),
            answer('S20', yes)
        ],
        Results
    ),
    member(
        result('C06', _, ['R06'], _, _, _),
        Results
    ).

test(diagnose_network_problem) :-
    diagnose(
        [
            answer('S18', yes),
            answer('S19', no)
        ],
        Results
    ),
    member(
        result('C20', _, ['R20'], _, _, _),
        Results
    ).

test(check_supporting_symptoms) :-
    diagnose(
        [
            answer('S01', yes),
            answer('S02', no),
            answer('S03', yes)
        ],
        Results
    ),
    member(
        result('C01', _, _, Supporting, _, _),
        Results
    ),
    Supporting == ['S01', 'S03', 'S02'].

test(check_explanation_and_solution) :-
    diagnose(
        [
            answer('S01', yes),
            answer('S02', no),
            answer('S03', yes)
        ],
        Results
    ),
    member(
        result('C01', _, _, _, Explanation, Solution),
        Results
    ),
    valid_qf_text(Explanation),
    valid_qf_text(Solution).

test(no_matching_diagnosis) :-
    findall(
        answer(Id, no),
        symptom(Id, _, _, _),
        Answers
    ),
    diagnose(Answers, Results),
    Results == [].

test(unknown_not_matching_yes_rule) :-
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

test(adaptive_unknown_flow) :-
    next_symptom(
        [answer('S01', unknown)],
        'S05'
    ).

:- end_tests(pc_doctor).
