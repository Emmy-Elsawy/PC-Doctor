import argparse
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
PYTHON_DIR = PROJECT_ROOT / "Python"
PROLOG_DIR = PROJECT_ROOT / "Prolog"

sys.path.insert(0, str(PYTHON_DIR))

import inference_engine
import knowledge_base as kb


def load_shared_test_cases():
    test_file = PYTHON_DIR / "tests" / "test_inference.py"
    spec = importlib.util.spec_from_file_location(
        "pc_doctor_shared_inference_tests", test_file
    )
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load shared tests: {test_file}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


TESTS = load_shared_test_cases()
TEST_CASES = TESTS.TEST_CASES


def expected_signature(expected):
    signature = []
    for cause_id, rule_ids in expected:
        symptoms = TESTS._expected_supporting(cause_id, rule_ids)
        signature.append(
            (cause_id, tuple(rule_ids), tuple(symptoms))
        )
    return signature


def result_signature(results):
    if not isinstance(results, list):
        raise ValueError("Diagnosis results must be a list; got " + type(results).__name__ + ": " + repr(results))

    signature = []
    for item in results:
        signature.append((
            str(item["cause_id"]),
            tuple(str(x) for x in item["matched_rule_ids"]),
            tuple(str(x) for x in item["supporting_symptoms"]),
        ))
    return signature


def find_swipl(requested=None):
    if requested:
        candidate = Path(requested)
        if candidate.is_file():
            return str(candidate)
        found = shutil.which(requested)
        if found:
            return found

    found = shutil.which("swipl")
    if found:
        return found

    common_paths = [
        Path(r"C:\Program Files\swipl\bin\swipl.exe"),
        Path(r"C:\Program Files (x86)\swipl\bin\swipl.exe"),
    ]
    for candidate in common_paths:
        if candidate.is_file():
            return str(candidate)

    return None


def prolog_atom(path):
    value = path.resolve().as_posix().replace("'", "''")
    return "'" + value + "'"


PROLOG_DRIVER = r"""
:- use_module(library(http/json)).
:- consult(@KB_PATH@).
:- consult(@ENGINE_PATH@).
:- initialization(main, main).

main :-
    ( catch(run_checker, Error, (handle_error(Error), fail)) ->
        halt(0)
    ;
        halt(2)
    ).

run_checker :-
    json_read_dict(user_input, Input),
    dict_pairs(Input.answers, _, Pairs),
    maplist(answer_from_pair, Pairs, Answers),
    ( current_predicate(diagnose/2) ->
        ( diagnose(Answers, Results) ->
            maplist(result_to_dict, Results, JsonResults),
            json_write_dict(current_output, _{results:JsonResults}, [width(0)]),
            nl
        ;
            throw(error(diagnosis_failed, diagnose/2))
        )
    ;
        throw(error(existence_error(procedure, diagnose/2), _))
    ).

answer_from_pair(Id0-State0, answer(Id, State)) :-
    as_atom(Id0, Id),
    as_atom(State0, State).

as_atom(Value, Atom) :-
    ( atom(Value) ->
        Atom = Value
    ; string(Value) ->
        atom_string(Atom, Value)
    ;
        term_to_atom(Value, Atom)
    ).

value_text(Value, Text) :-
    ( string(Value) ->
        Text = Value
    ; atom(Value) ->
        atom_string(Value, Text)
    ;
        term_string(Value, Text)
    ).

result_to_dict(
    result(CauseId, CauseName, RuleIds, Symptoms, Explanation, Solution),
    Dict
) :-
    value_text(CauseId, CauseIdText),
    value_text(CauseName, CauseNameText),
    maplist(value_text, RuleIds, RuleTexts),
    maplist(value_text, Symptoms, SymptomTexts),
    value_text(Explanation, ExplanationText),
    value_text(Solution, SolutionText),
    Dict = _{
        cause_id: CauseIdText,
        cause_name: CauseNameText,
        matched_rule_ids: RuleTexts,
        supporting_symptoms: SymptomTexts,
        explanation: ExplanationText,
        recommended_solution: SolutionText
    }.

handle_error(Error) :-
    message_to_string(Error, Message),
    json_write_dict(current_output, _{error:Message}, [width(0)]),
    nl,
    fail.
"""


def create_prolog_driver(folder):
    kb_file = PROLOG_DIR / "knowledge_base.pl"
    engine_file = PROLOG_DIR / "inference_engine.pl"

    if not kb_file.is_file():
        raise FileNotFoundError(kb_file)
    if not engine_file.is_file():
        raise FileNotFoundError(engine_file)

    source = (
        PROLOG_DRIVER
        .replace("@KB_PATH@", prolog_atom(kb_file))
        .replace("@ENGINE_PATH@", prolog_atom(engine_file))
    )

    driver_file = Path(folder) / "pc_doctor_g4_driver.pl"
    driver_file.write_text(source, encoding="utf-8")
    return driver_file


def run_prolog_case(swipl, driver_file, answers):
    command = [swipl, "-q", "-s", str(driver_file), "--"]
    payload = json.dumps({"answers": answers})

    try:
        process = subprocess.run(
            command,
            input=payload,
            text=True,
            capture_output=True,
            timeout=20,
            cwd=str(PROJECT_ROOT),
        )
    except subprocess.TimeoutExpired:
        return None, "SWI-Prolog timed out."
    except OSError as exc:
        return None, str(exc)

    response = None
    for line in reversed(process.stdout.splitlines()):
        try:
            response = json.loads(line)
            break
        except json.JSONDecodeError:
            continue

    if response is None:
        detail = process.stderr.strip() or process.stdout.strip()
        return None, detail or "Prolog returned no readable JSON."

    if "error" in response:
        return None, str(response["error"]) or "Prolog driver reported an unspecified error."

    if process.returncode != 0:
        return None, process.stderr.strip() or "Prolog process failed."

    if "results" not in response:
        return None, "Prolog JSON response has no 'results' field."

    return response["results"], None


def main():
    parser = argparse.ArgumentParser(
        description="PC Doctor G4 Python/Prolog equivalence checker"
    )
    parser.add_argument(
        "--swipl",
        help="Optional full path to swipl.exe",
    )
    args = parser.parse_args()

    print("=" * 68)
    print("PC DOCTOR - G4 CROSS-IMPLEMENTATION EQUIVALENCE CHECK")
    print("=" * 68)
    print(f"Shared test cases: {len(TEST_CASES)}")

    python_signatures = {}
    python_passed = 0

    print("\n[1/2] Checking Python implementation...")

    for test_id, answers, expected in TEST_CASES:
        try:
            actual = result_signature(inference_engine.diagnose(answers))
            target = expected_signature(expected)
            python_signatures[test_id] = actual

            if actual == target:
                python_passed += 1
                print(f"  {test_id}: PASS")
            else:
                print(f"  {test_id}: FAIL")
                print(f"      Expected: {target}")
                print(f"      Actual:   {actual}")

        except Exception as exc:
            python_signatures[test_id] = None
            print(f"  {test_id}: ERROR - {exc}")

    print(f"\nPython result: {python_passed}/{len(TEST_CASES)} passed")

    print("\n[2/2] Checking Prolog implementation...")

    swipl = find_swipl(args.swipl)
    prolog_signatures = {}
    prolog_passed = 0
    prolog_block_reason = None

    if swipl is None:
        prolog_block_reason = (
            "SWI-Prolog executable was not found. "
            "Use --swipl with the full path to swipl.exe."
        )
    else:
        print(f"Using SWI-Prolog: {swipl}")

        with tempfile.TemporaryDirectory(prefix="pc_doctor_g4_") as temp_dir:
            try:
                driver_file = create_prolog_driver(temp_dir)

                for test_id, answers, expected in TEST_CASES:
                    prolog_rows, error = run_prolog_case(
                        swipl, driver_file, answers
                    )

                    if error:
                        if (
                            "not implemented" in error.lower()
                            or "diagnose/2" in error
                        ):
                            prolog_block_reason = error
                            break

                        prolog_signatures[test_id] = None
                        print(f"  {test_id}: ERROR - {error}")
                        continue

                    try:
                        actual = result_signature(prolog_rows)
                        target = expected_signature(expected)
                        prolog_signatures[test_id] = actual

                        if actual == target:
                            prolog_passed += 1
                            print(f"  {test_id}: PASS")
                        else:
                            print(f"  {test_id}: FAIL")
                            print(f"      Expected: {target}")
                            print(f"      Actual:   {actual}")

                    except Exception as exc:
                        prolog_signatures[test_id] = None
                        print(f"  {test_id}: ERROR - {exc}")

            except Exception as exc:
                prolog_block_reason = str(exc)

    if prolog_block_reason:
        for test_id, _, _ in TEST_CASES:
            prolog_signatures.setdefault(test_id, None)

        print(f"\nProlog check BLOCKED: {prolog_block_reason}")

    print("\n" + "=" * 68)
    print("G4 SUMMARY")
    print("=" * 68)
    print(f"Python expected matches: {python_passed}/{len(TEST_CASES)}")

    if prolog_block_reason:
        print("Prolog expected matches: BLOCKED")
        print("Cross-implementation equivalence: BLOCKED")
    else:
        print(f"Prolog expected matches: {prolog_passed}/{len(TEST_CASES)}")

        equivalent = 0
        for test_id, _, _ in TEST_CASES:
            if (
                python_signatures.get(test_id) is not None
                and prolog_signatures.get(test_id) is not None
                and python_signatures[test_id] == prolog_signatures[test_id]
            ):
                equivalent += 1

        print(f"Python/Prolog identical cases: {equivalent}/{len(TEST_CASES)}")

        if (
            python_passed == len(TEST_CASES)
            and prolog_passed == len(TEST_CASES)
            and equivalent == len(TEST_CASES)
        ):
            print("\nG4 STATUS: PASS")
            return 0

        print("\nG4 STATUS: FAIL")
        return 1

    if python_passed != len(TEST_CASES):
        print("Python implementation also needs fixes.")

    print("\nG4 STATUS: NOT READY")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
