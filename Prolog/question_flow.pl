% PC Doctor — Prolog Question Flow
% Owner: Person 3
% PLACEHOLDER — implement per team plan §11 (Person 3).
% Category selection (multi-select required: rules R03/R16 span categories),
% symptom prompts with yes/no/unknown, input validation, results display helpers.

% =========================================================
% PC DOCTOR - QUESTION FLOW
% Owner: Person 3
% Automatic Adaptive Symptom Questioning
% =========================================================

:- use_module(library(readutil)).


% ---------------------------------------------------------
% 1. START DIAGNOSIS
% ---------------------------------------------------------

start_diagnosis :-

    format('~n========================================~n', []),
    format('          PC DOCTOR DIAGNOSIS~n', []),
    format('========================================~n', []),

    format('Please answer the following questions.~n', []),
    format('You can enter yes, no, or unknown.~n', []),

    collect_answers(Answers),

    format('~nDiagnosis process completed.~n', []),

    diagnose(Answers, Results),

    display_results(Results).


% ---------------------------------------------------------
% 2. COLLECT USER ANSWERS
% ---------------------------------------------------------

collect_answers(Answers) :-

    collect_answers([], Answers).


collect_answers(CurrentAnswers, FinalAnswers) :-

    (
        next_symptom(CurrentAnswers, SymptomId)
    ->
        ask_question(SymptomId, State),

        append(
            CurrentAnswers,
            [answer(SymptomId, State)],
            UpdatedAnswers
        ),

        collect_answers(UpdatedAnswers, FinalAnswers)

    ;
        FinalAnswers = CurrentAnswers
    ).


% ---------------------------------------------------------
% 3. SELECT NEXT RELEVANT SYMPTOM
% ---------------------------------------------------------

next_symptom(Answers, SymptomId) :-

    symptom(SymptomId, _, _, _),

    \+ memberchk(answer(SymptomId, _), Answers),

    diagnostic_rule(_, Conditions, _),

    rule_still_possible(Answers, Conditions),

    member(Condition, Conditions),

    Condition =.. [_, SymptomId],

    !.


% ---------------------------------------------------------
% 4. CHECK WHETHER A RULE IS STILL POSSIBLE
% ---------------------------------------------------------

rule_still_possible(Answers, Conditions) :-

    forall(
        member(Condition, Conditions),

        condition_not_ruled_out(Condition, Answers)
    ).


condition_not_ruled_out(Condition, Answers) :-

    Condition =.. [ExpectedState, SymptomId],

    (
        memberchk(answer(SymptomId, ActualState), Answers)
    ->
        ActualState == ExpectedState

    ;
        true
    ).


% ---------------------------------------------------------
% 5. DISPLAY QUESTION AND GET ANSWER
% ---------------------------------------------------------

ask_question(SymptomId, State) :-

    symptom(SymptomId, _, Category, Question),

    format('~n----------------------------------------~n', []),

    format('[~w] ~w~n', [Category, SymptomId]),

    format('~s~n', [Question]),

    read_user_answer(State).


% ---------------------------------------------------------
% 6. READ AND VALIDATE USER ANSWER
% ---------------------------------------------------------

read_user_answer(State) :-

    format('Your answer (yes/no/unknown): ', []),

    flush_output,

    read_line_to_string(user_input, Input),

    (
        Input == end_of_file
    ->
        State = unknown

    ;
        normalize_answer_input(Input, State)
    ->
        true

    ;
        format(
            'Invalid input. Please enter yes, no, or unknown.~n',
            []
        ),

        read_user_answer(State)
    ).


% ---------------------------------------------------------
% 7. NORMALIZE USER INPUT
% ---------------------------------------------------------

normalize_answer_input(Input, State) :-

    string(Input),

    normalize_space(string(CleanInput), Input),

    string_lower(CleanInput, LowerInput),

    (
        memberchk(LowerInput, ["yes", "y"])
    ->
        State = yes

    ;
        memberchk(LowerInput, ["no", "n"])
    ->
        State = no

    ;
        memberchk(
            LowerInput,
            [
                "unknown",
                "u",
                "not sure",
                "dont know",
                "don't know"
            ]
        )
    ->
        State = unknown
    ).


% ---------------------------------------------------------
% 8. DISPLAY DIAGNOSIS RESULTS
% ---------------------------------------------------------

display_results([]) :-

    format('~n========================================~n', []),

    format('No matching diagnosis was found.~n', []),

    format(
        'Please review your symptoms or seek technical assistance.~n',
        []
    ),

    format('========================================~n', []).


display_results(Results) :-

    Results \= [],

    format('~n========================================~n', []),

    format('          DIAGNOSIS RESULTS~n', []),

    format('========================================~n', []),

    display_diagnosis_list(Results),

    format('========================================~n', []).


% ---------------------------------------------------------
% 9. DISPLAY EACH DIAGNOSIS
% ---------------------------------------------------------

display_diagnosis_list([]).


display_diagnosis_list(

    [
        result(
            CauseId,
            CauseName,
            RuleIds,
            SupportingSymptoms,
            Explanation,
            Solution
        )
        | Rest
    ]

) :-

    format('~nPossible Cause: ~s~n', [CauseName]),

    format('Cause ID: ~w~n', [CauseId]),

    format('Matching Rules: ~w~n', [RuleIds]),

    format(
        'Supporting Symptoms: ~w~n',
        [SupportingSymptoms]
    ),

    format('Explanation: ~s~n', [Explanation]),

    format(
        'Recommended Solution: ~s~n',
        [Solution]
    ),

    display_diagnosis_list(Rest).


% =========================================================
% END OF QUESTION FLOW
% =========================================================

