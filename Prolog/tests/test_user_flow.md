# User Flow Manual Checklist (`test_user_flow.md`)

Use this checklist to verify the interactive CLI / user flow manually before gate sign-off.
Verified on 2026-12-07 against `swipl -s main.pl` (SWI-Prolog 11.0.1, Windows).

- [x] **Main menu**: Displays options 1–4 clearly; invalid selections (e.g. `9`) show "Invalid choice. Please enter a number from 1 to 4." and return to the menu; `4` exits with a goodbye message.
- [x] **Adaptive questioning**: No separate category-selection step — the flow asks only symptoms that appear in rules still possible given answers so far (verified: scenario answers produced 15 targeted questions, not all 22). Cross-category rules (e.g. R03, R16) are still reachable because questioning is driven by rule relevance, not category boundaries.
- [x] **Prompt validation**: Accepts `yes`/`y`, `no`/`n`, `unknown`/`u`/`not sure`/`don't know`; rejects invalid input (e.g. `bogus`) with "Invalid input. Please enter yes, no, or unknown." and re-prompts without crashing.
- [x] **Results display**: Shows possible cause name, cause ID, matching rule IDs, supporting symptoms, explanation, and recommended solution. Verified scenario 1 (S01=yes, S02=no, S03=yes, rest=no) → C01 "Dust-blocked ventilation" via R01.
- [x] **EOF handling**: End-of-input during questioning is treated as `unknown`; end-of-input at the main menu prints "Exiting PC Doctor..." and terminates cleanly.
- [x] **Empty-result UX**: All-unknown / insufficient answers shows "No matching diagnosis was found. Please review your symptoms or seek technical assistance." — no error, returns to main menu.
