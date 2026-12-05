
:- use_module(library(readutil)).
:- use_module(library(lists)).

% ========================================
% START DIAGNOSIS
% ========================================

start_diagnosis :-
    choose_categories(SelectedCategories),
    (
        SelectedCategories = []
    ->
        format('No categories selected. Returning to main menu.~n', [])
    ;
        nl,
        format('Starting diagnosis for selected categories...~n', []),
        collect_answers(SelectedCategories, [], Answers),
        diagnose(Answers, Results),
        display_results(Results)
    ).


% ========================================
% CATEGORY SELECTION
% ========================================

choose_categories(SelectedCategories) :-
    setof(
        Category,
        Id^Symbol^Question^symptom(Id, Symbol, Category, Question),
        Categories
    ),
    display_categories(Categories, 1),
    nl,
    format('Select one or more categories.~n', []),
    format('Enter category numbers separated by commas (example: 1,3): ', []),
    flush_output,
    read_line_to_string(user_input, Input),
    (
        Input == end_of_file
    ->
        SelectedCategories = []
    ;
        parse_category_selection(Input, Categories, SelectedCategories)
    ).

display_categories([], _).

display_categories([Category|Rest], Index) :-
    format('~d. ~w~n', [Index, Category]),
    NextIndex is Index + 1,
    display_categories(Rest, NextIndex).


parse_category_selection(Input, Categories, SelectedCategories) :-
    split_string(Input, ",", " \t", Parts),
    (
        Parts \= [],
        maplist(parse_category_index(Categories), Parts, Selected),
        Selected \= []
    ->
        sort(Selected, SelectedCategories),
        nl,
        format('Selected categories: ~w~n', [SelectedCategories])
    ;
        nl,
        format('Invalid selection. Please enter valid category numbers.~n', []),
        choose_categories(SelectedCategories)
    ).


parse_category_index(Categories, Part, Category) :-
    number_string(Index, Part),
    integer(Index),
    Index > 0,
    nth1(Index, Categories, Category).


% ========================================
% COLLECT ANSWERS
% ========================================

collect_answers(Categories, Answers, FinalAnswers) :-
    (
        next_symptom(Categories, Answers, SymptomId)
    ->
        ask_question(SymptomId, State),
        (
            State == eof
        ->
            FinalAnswers = Answers
        ;
            append(Answers, [answer(SymptomId, State)], UpdatedAnswers),
            collect_answers(Categories, UpdatedAnswers, FinalAnswers)
        )
    ;
        FinalAnswers = Answers
    ).


% ========================================
% ADAPTIVE QUESTION SELECTION
% ========================================

next_symptom(Categories, Answers, SymptomId) :-
    symptom(SymptomId, _, Category, _),
    memberchk(Category, Categories),
    \+ memberchk(answer(SymptomId, _), Answers),
    diagnostic_rule(_, Conditions, _),
    rule_still_possible(Answers, Conditions),
    member(Condition, Conditions),
    Condition =.. [_, SymptomId],
    !.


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


% ========================================
% ASK SYMPTOM QUESTIONS
% ========================================

ask_question(SymptomId, State) :-
    symptom(SymptomId, _, Category, Question),
    nl,
    format('----------------------------------------~n', []),
    format('[~w] ~w~n', [SymptomId, Category]),
    format('~s~n', [Question]),
    read_user_answer(State).


% ========================================
% READ AND VALIDATE USER ANSWERS
% ========================================

read_user_answer(State) :-
    format('Answer (yes / no / unknown): ', []),
    flush_output,
    read_line_to_string(user_input, Input),
    (
        Input == end_of_file
    ->
        State = eof
    ;
        normalize_answer_input(Input, State)
    ->
        true
    ;
        format('Invalid input. Please enter yes, no, or unknown.~n', []),
        read_user_answer(State)
    ).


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
            ["unknown", "u", "not sure", "dont know", "don't know"]
        )
    ->
        State = unknown
    ).


% ========================================
% DISPLAY DIAGNOSIS RESULTS
% ========================================

display_results([]) :-
    nl,
    format('========================================~n', []),
    format('           DIAGNOSIS RESULTS~n', []),
    format('========================================~n', []),
    format('Not enough information to identify a matching cause.~n', []),
    format('Try selecting more categories or providing more answers.~n', []),
    format('========================================~n', []).


display_results(Results) :-
    Results \= [],
    nl,
    format('========================================~n', []),
    format('           DIAGNOSIS RESULTS~n', []),
    format('========================================~n', []),
    display_diagnosis_list(Results),
    format('========================================~n', []).


% ========================================
% DISPLAY EACH DIAGNOSIS
% ========================================

display_diagnosis_list([]).

display_diagnosis_list([
    result(
        CauseId,
        CauseName,
        RuleIds,
        SupportingSymptoms,
        Explanation,
        Solution
    )|Rest
]) :-
    nl,
    format('Possible Cause: ~s~n', [CauseName]),
    format('Cause ID: ~w~n', [CauseId]),
    format('Matching Rule IDs: ~w~n', [RuleIds]),
    format('Supporting Symptoms:~n', []),
    display_supporting_symptoms(SupportingSymptoms),
    format('Explanation: ~s~n', [Explanation]),
    format('Recommended Solution: ~s~n', [Solution]),
    format('----------------------------------------~n', []),
    display_diagnosis_list(Rest).


% ========================================
% DISPLAY SUPPORTING SYMPTOMS
% ========================================

display_supporting_symptoms([]) :-
    format('  None~n', []).

display_supporting_symptoms([SymptomId|Rest]) :-
    (
        symptom(SymptomId, _, _, Question)
    ->
        format('  - ~w: ~s~n', [SymptomId, Question])
    ;
        format('  - ~w~n', [SymptomId])
    ),
    display_supporting_symptoms(Rest).

