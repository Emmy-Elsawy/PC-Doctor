% PC Doctor — Prolog entry point
% Owner: Person 3
% PLACEHOLDER — implement terminal UI per team plan.
% Load order matters: consult dependencies BEFORE initialization.
:- ['knowledge_base.pl', 'inference_engine.pl', 'question_flow.pl'].
:- initialization(main, main).

main :-
    format('PC Doctor (Prolog) — not yet implemented. ~n', []),
    halt.

:- use_module(library(readutil)).

% Load project files
:- ['knowledge_base.pl'].
:- ['inference_engine.pl'].
:- ['question_flow.pl'].

% Start the application
:- initialization(main, main).


% ========================================
% MAIN APPLICATION
% ========================================

main :-
    print_welcome,
    main_menu.


% ========================================
% WELCOME SCREEN
% ========================================

print_welcome :-
    nl,
    format('========================================~n', []),
    format('             PC DOCTOR SYSTEM~n', []),
    format('       Prolog Expert System for PC~n', []),
    format('========================================~n', []),
    format('Welcome! Let us help you diagnose your PC problems.~n', []),
    nl.


% ========================================
% MAIN MENU
% ========================================

main_menu :-
    nl,
    format('============== MAIN MENU ==============~n', []),
    format('1. Start PC Diagnosis~n', []),
    format('2. View Available Symptoms~n', []),
    format('3. View System Information~n', []),
    format('4. Exit~n', []),
    format('========================================~n', []),
    format('Choose an option (1-4): ', []),
    flush_output,
    read_line_to_string(user_input, Input),
    handle_menu_choice(Input).


% ========================================
% HANDLE MENU CHOICES
% ========================================

handle_menu_choice("1") :-
    nl,
    format('Starting PC Diagnosis...~n', []),
    start_diagnosis,
    main_menu.

handle_menu_choice("2") :-
    nl,
    display_available_symptoms,
    main_menu.

handle_menu_choice("3") :-
    nl,
    display_system_information,
    main_menu.

handle_menu_choice("4") :-
    nl,
    format('Thank you for using PC Doctor!~n', []),
    format('Goodbye!~n', []).

handle_menu_choice(end_of_file) :-
    nl,
    format('Exiting PC Doctor...~n', []).

handle_menu_choice(_) :-
    nl,
    format('Invalid choice. Please enter a number from 1 to 4.~n', []),
    main_menu.


% ========================================
% DISPLAY AVAILABLE SYMPTOMS
% ========================================

display_available_symptoms :-
    format('========== AVAILABLE SYMPTOMS ==========~n', []),
    forall(
        symptom(Id, _, Category, Question),
        format('~w [~w]: ~s~n', [Id, Category, Question])
    ),
    format('========================================~n', []).


% ========================================
% SYSTEM INFORMATION
% ========================================

display_system_information :-
    format('========== SYSTEM INFORMATION ==========~n', []),
    format('Project: PC Doctor~n', []),
    format('Language: Prolog~n', []),
    format('System Type: Rule-Based Expert System~n', []),
    format('Knowledge Base: knowledge_base.pl~n', []),
    format('Inference Engine: inference_engine.pl~n', []),
    format('Question Flow: question_flow.pl~n', []),
    format('========================================~n', []).


