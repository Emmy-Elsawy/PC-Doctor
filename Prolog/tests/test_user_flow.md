# User Flow Manual Checklist (`test_user_flow.md`)

Use this checklist to verify the interactive CLI / user flow manually before gate sign-off:

- [ ] **Main menu**: Displays options clearly and responds properly to valid and invalid selections.
- [ ] **Category selection**: Allows choosing a category cleanly and starts/filters the flow as expected.
- [ ] **Prompt validation**: Accepts valid answers (`yes`/`y`, `no`/`n`, `unknown`) and handles invalid input cleanly without crashing.
- [ ] **Results display**: Shows diagnosed cause(s), supporting symptoms, explanation, and solution clearly.
- [ ] **EOF handling**: Exits or handles end-of-input gracefully.
- [ ] **Empty-result UX**: Shows a clear message when no diagnosis matches the user's answers.
