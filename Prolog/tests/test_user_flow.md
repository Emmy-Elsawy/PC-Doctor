
:- use_module(library(plunit)).

:- consult('knowledge_base.pl').
:- consult('inference_engine.pl').
:- consult('question_flow.pl').

:- begin_tests(pc_doctor).

% Test 1: Check that all symptoms exist
test(symptoms_are_available) :-
    findall(Id, symptom(Id, _, _, _), Symptoms),
    length(Symptoms, 22).

% Test 2: Accept yes answer
test(accept_yes) :-
    normalize_answer_input("yes", yes).

% Test 3: Accept no answer
test(accept_no) :-
    normalize_answer_input("no", no).

% Test 4: Accept unknown answer
test(accept_unknown) :-
    normalize_answer_input("unknown", unknown).

% Test 5: Accept short answers
test(accept_short_yes) :-
    normalize_answer_input("y", yes).

test(accept_short_no) :-
    normalize_answer_input("n", no).

% Test 6: Reject invalid input
test(reject_invalid_input, [fail]) :-
    normalize_answer_input("hello", _).

% Test 7: Diagnose dust-blocked ventilation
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

% Test 8: Diagnose cooling fan malfunction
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

% Test 9: Diagnose charger problem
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

% Test 10: Diagnose network configuration problem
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

% Test 11: Check supporting symptoms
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

% Test 12: Check explanation and solution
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
    string(Explanation),
    string(Solution).

% Test 13: No matching diagnosis
test(no_matching_diagnosis) :-
    findall(
        answer(Id, no),
        symptom(Id, _, _, _),
        Answers
    ),
    diagnose(Answers, Results),
    Results == [].

% Test 14: Unknown must not match a yes condition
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

% Test 15: Adaptive flow should ask S02 after S01 is unknown
test(adaptive_unknown_flow) :-
    next_symptom(
        [answer('S01', unknown)],
        'S02'
    ).

:- end_tests(pc_doctor).

