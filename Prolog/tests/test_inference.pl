% PC DOCTOR - PROLOG INFERENCE TESTS
% Owner: Person 2
% Run from the Prolog directory with:
%   swipl -q -s tests/test_inference.pl -g run_tests -t halt
%
% These tests load the production Knowledge Base and inference engine.
% The deduplication fixture is test-only; it does not modify knowledge_base.pl.

:- use_module(library(plunit)).
:- use_module(library(lists)).

% Allow only the test-only fixture facts to be added and removed.
:- dynamic diagnostic_rule/3.
:- dynamic rule_reason/2.

:- prolog_load_context(directory, TestDir),
   directory_file_path(TestDir, '..', PrologDir),
   directory_file_path(PrologDir, 'knowledge_base.pl', KnowledgeBase),
   directory_file_path(PrologDir, 'inference_engine.pl', InferenceEngine),
   consult(KnowledgeBase),
   consult(InferenceEngine).

% Extract the ordered CauseId list from diagnose/2 output.
result_cause_ids(Results, CauseIds) :-
    findall(CauseId,
            member(result(CauseId, _, _, _, _, _), Results),
            CauseIds).

% Extract ordered CauseId-RuleIds pairs from diagnose/2 output.
result_rule_pairs(Results, Pairs) :-
    findall(CauseId-RuleIds,
            member(result(CauseId, _, RuleIds, _, _, _), Results),
            Pairs).

% Normalize atom/string result fields for contract comparisons.
text_string(Text, String) :-
    format(string(String), '~s', [Text]).

% Expected supporting symptoms follow rule-condition order without duplicates.
expected_supporting_symptoms(RuleIds, Symptoms) :-
    findall(
        SymptomId,
        (
            member(RuleId, RuleIds),
            diagnostic_rule(RuleId, Conditions, _),
            member(Condition, Conditions),
            Condition =.. [_, SymptomId]
        ),
        AllSymptoms
    ),
    list_to_set(AllSymptoms, Symptoms).

expected_explanation(RuleIds, Explanation) :-
    findall(
        Text,
        (
            member(RuleId, RuleIds),
            rule_reason(RuleId, Text)
        ),
        Texts
    ),
    atomic_list_concat(Texts, ' ', Explanation).

verify_expected_result(Results, CauseId-RuleIds) :-
    memberchk(
        result(CauseId, CauseName, ActualRuleIds, SupportingSymptoms,
               Explanation, Solution),
        Results
    ),
    assertion(ActualRuleIds == RuleIds),
    expected_supporting_symptoms(RuleIds, ExpectedSymptoms),
    assertion(SupportingSymptoms == ExpectedSymptoms),
    cause(CauseId, _, ExpectedCauseName, _, _),
    text_string(CauseName, ActualCauseName),
    text_string(ExpectedCauseName, ExpectedCauseNameText),
    assertion(ActualCauseName == ExpectedCauseNameText),
    solution(CauseId, ExpectedSolution),
    text_string(Solution, ActualSolution),
    text_string(ExpectedSolution, ExpectedSolutionText),
    assertion(ActualSolution == ExpectedSolutionText),
    expected_explanation(RuleIds, ExpectedExplanation),
    text_string(Explanation, ActualExplanation),
    text_string(ExpectedExplanation, ExpectedExplanationText),
    assertion(ActualExplanation == ExpectedExplanationText).

% Check cause/rule ordering plus every contract field on each result.
expect_diagnosis(Answers, ExpectedPairs) :-
    diagnose(Answers, Results),
    result_rule_pairs(Results, ActualPairs),
    assertion(ActualPairs == ExpectedPairs),
    maplist(verify_expected_result(Results), ExpectedPairs).

:- begin_tests(pc_doctor_inference).

% T01-T18: individual diagnostic rules
test(t01_r01_dust_blocked_ventilation) :-
    expect_diagnosis([answer('S01',yes), answer('S03',yes), answer('S02',no)],
                     ['C01'-['R01']]).

test(t02_r02_cooling_fan) :-
    expect_diagnosis([answer('S01',yes), answer('S02',yes), answer('S03',yes)],
                     ['C02'-['R02']]).

test(t03_r03_excessive_system_load) :-
    expect_diagnosis([answer('S01',yes), answer('S14',yes)],
                     ['C03'-['R03']]).

test(t04_r05_battery_degradation) :-
    expect_diagnosis([answer('S05',yes), answer('S06',yes)],
                     ['C05'-['R05']]).

test(t05_r06_charger_problem) :-
    expect_diagnosis([answer('S07',yes), answer('S20',yes)],
                     ['C06'-['R06']]).

test(t06_r07_battery_or_charging_circuit) :-
    expect_diagnosis([answer('S07',yes), answer('S20',no)],
                     ['C07'-['R07']]).

test(t07_r08_power_supply) :-
    expect_diagnosis([answer('S08',yes)],
                     ['C08'-['R08']]).

test(t08_r09_ram_detection) :-
    expect_diagnosis([answer('S09',yes), answer('S11',yes)],
                     ['C09'-['R09']]).

test(t09_r11_storage_or_os) :-
    expect_diagnosis([answer('S10',yes), answer('S12',yes)],
                     ['C11'-['R11']]).

test(t10_r12_display_or_graphics) :-
    expect_diagnosis([answer('S09',yes), answer('S21',yes)],
                     ['C12'-['R12']]).

test(t11_r13_high_cpu_consumption) :-
    expect_diagnosis([answer('S13',yes), answer('S14',yes), answer('S22',no)],
                     ['C13'-['R13']]).

test(t12_r14_insufficient_ram) :-
    expect_diagnosis([answer('S13',yes), answer('S15',yes)],
                     ['C14'-['R14']]).

test(t13_r15_background_apps) :-
    expect_diagnosis([answer('S13',yes), answer('S14',yes), answer('S22',yes)],
                     ['C15'-['R15']]).

test(t14_r16_general_performance_degradation) :-
    expect_diagnosis([answer('S13',yes), answer('S12',yes)],
                     ['C16'-['R16']]).

test(t15_r17_wifi_adapter_disabled) :-
    expect_diagnosis([answer('S16',yes)],
                     ['C17'-['R17']]).

test(t16_r18_wifi_authentication) :-
    expect_diagnosis([answer('S17',yes)],
                     ['C18'-['R18']]).

test(t17_r19_router_or_isp) :-
    expect_diagnosis([answer('S18',yes), answer('S19',yes)],
                     ['C19'-['R19']]).

test(t18_r20_computer_network_configuration) :-
    expect_diagnosis([answer('S18',yes), answer('S19',no)],
                     ['C20'-['R20']]).

% T19-T20: no-match cases
test(t19_all_unknown) :-
    expect_diagnosis([], []).

test(t20_unrelated_answers) :-
    expect_diagnosis([answer('S02',yes), answer('S04',yes), answer('S05',yes)], []).

% T21 and T31: multiple diagnoses from one answer set
test(t21_multiple_diagnoses) :-
    expect_diagnosis([answer('S01',yes), answer('S02',yes),
                      answer('S03',yes), answer('S14',yes)],
                     ['C02'-['R02'], 'C03'-['R03']]).

% T22-T26: unknown must not satisfy positive or negative conditions
test(t22_unknown_negative_condition_does_not_match) :-
    expect_diagnosis([answer('S01',yes), answer('S03',yes),
                      answer('S02',unknown)], []).

test(t23_unknown_positive_condition_does_not_match) :-
    expect_diagnosis([answer('S07',yes), answer('S20',unknown)], []).

test(t24_unknown_negative_condition_r10_does_not_match) :-
    expect_diagnosis([answer('S10',yes), answer('S12',unknown)], []).

test(t25_unknown_negative_condition_r20_does_not_match) :-
    expect_diagnosis([answer('S18',yes), answer('S19',unknown)], []).

test(t26_unknown_negative_condition_r13_does_not_match) :-
    expect_diagnosis([answer('S13',yes), answer('S14',yes),
                      answer('S22',unknown)], []).

% T27-T28: remaining single-rule cases
test(t27_r04_thermal_shutdown_risk) :-
    expect_diagnosis([answer('S01',yes), answer('S04',yes)],
                     ['C04'-['R04']]).

test(t28_r10_boot_configuration) :-
    expect_diagnosis([answer('S10',yes), answer('S12',no)],
                     ['C10'-['R10']]).

% T29-T30: empty and invalid-state inputs
test(t29_empty_input) :-
    expect_diagnosis([], []).

test(t30_invalid_state_is_unknown) :-
    expect_diagnosis([answer('S08',maybe)], []).

% T31: two independent diagnoses from one answer set
test(t31_two_startup_diagnoses) :-
    expect_diagnosis([answer('S09',yes), answer('S11',yes),
                      answer('S21',yes)],
                     ['C09'-['R09'], 'C12'-['R12']]).

% T32: incomplete evidence must not trigger a multi-condition rule
test(t32_incomplete_overheating_evidence) :-
    expect_diagnosis([answer('S01',yes)], []).

% Prolog-specific boundary tests
test(pt_b1_invalid_state_normalized_to_unknown) :-
    expect_diagnosis([answer('S08',maybe)], []).

test(pt_b2_invalid_symptom_id_ignored) :-
    expect_diagnosis([answer('S99',yes)], []).

test(pt_b3_first_duplicate_answer_wins) :-
    expect_diagnosis([answer('S08',no), answer('S08',yes)], []).

% Test-only deduplication fixture. The production Knowledge Base remains unchanged.
test(deduplicate_two_rules_for_one_cause,
     [setup((assertz(user:diagnostic_rule('RT1', [yes('S22')], 'C08')),
             assertz(user:diagnostic_rule('RT2', [yes('S06')], 'C08')),
             assertz(user:rule_reason('RT1', "Test fixture rule one.")),
             assertz(user:rule_reason('RT2', "Test fixture rule two.")))),
      cleanup((retractall(user:diagnostic_rule('RT1', _, _)),
               retractall(user:diagnostic_rule('RT2', _, _)),
               retractall(user:rule_reason('RT1', _)),
               retractall(user:rule_reason('RT2', _))))]) :-
    diagnose([answer('S22',yes), answer('S06',yes)], Results),
    verify_expected_result(Results, 'C08'-['RT1','RT2']).

:- end_tests(pc_doctor_inference).
