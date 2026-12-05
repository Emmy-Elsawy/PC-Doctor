# Contribution Guide — Git Workflow

## Branches

- `main` — stable release branch.
- `develop` — integration branch. All feature work merges here first.
- Feature branches (exact names):
  - `prolog/knowledge-base` (Person 1)
  - `prolog/inference-engine` (Person 2)
  - `prolog/interface` (Person 3)
  - `python/inference-engine` (Person 4)
  - `python/interface` (Person 5)

## Workflow

1. Branch from `develop`:
   `git fetch origin && git checkout develop && git pull`
   `git checkout -b <feature-branch>`
2. Implement only your owned files (see ownership table below). Run your tests.
3. Commit and push:
   `git add <files>` (never `git add .` blindly) `git commit -m "..."`
   `git push -u origin <feature-branch>`
4. Open a pull request **targeting `develop`** describing changes and tests run.
5. A reviewer (Person 4 or Person 5) reviews; on approval it is merged into `develop`.
6. After integration testing, `develop` is merged into `main`.

## Merge permissions (hard rule)

- **Only Person 4 and Person 5** may merge pull requests into `develop`.
- **Only Person 4 and Person 5** may merge `develop` into `main`.
- Everyone else (Persons 1–3) must work through feature branches and PRs.
- Person 4 and Person 5 should review each other's substantive PRs when possible
  and avoid self-merging substantive changes when the other is available.
- GitHub-side enforcement (branch protection / CODEOWNERS) is a manual setup task
  for Person 4 and Person 5 — see "Manual setup tasks" below.

## Rules

- No direct pushes to `main` or `develop`.
- No force-push to shared branches. Rebase your feature branch instead:
  `git fetch origin && git rebase origin/develop`.
- Keep PRs small and frequent.
- Never break the interfaces in the team plan without an agreed PR.
- Never commit secrets, credentials, or `.env` files.
- Do not edit files owned by another person; propose changes via PR.

## File ownership

| Person | Files |
|---|---|
| Person 1 | `Prolog/knowledge_base.pl` |
| Person 2 | `Prolog/inference_engine.pl`, `Prolog/tests/test_inference.pl` |
| Person 3 | `Prolog/main.pl`, `Prolog/question_flow.pl`, `Prolog/tests/test_diagnostics.pl`, `Prolog/tests/test_user_flow.md`, `README.md`, `docs/*`, `deliverables/presentation/`, `deliverables/report/` |
| Person 4 | `Python/knowledge_base.py`, `Python/inference_engine.py`, `Python/tests/test_inference.py` |
| Person 5 | `Python/diagnosis_interpreter.py`, `Python/app.py`, `Python/ui/*`, `Python/tests/test_interpretation.py`, `Python/tests/test_ui_integration.py`, `Python/requirements.txt`, `Python/README.md`, `deliverables/screenshots/` |

## Conflict resolution

- File-level conflicts: the file owner resolves content; the merger resolves mechanics.
- Contract/interface conflicts: stop and agree as a team before merging.
- Never resolve a conflict by deleting the other side's work.

## Manual setup tasks (Person 4 / Person 5)

- [ ] Add all five members as collaborators (requires their GitHub usernames —
      not yet known; collect them at kickoff).
- [ ] Enable branch protection on `main` and `develop` (require PR, no direct
      pushes) if the plan tier allows.
- [ ] Optionally add a CODEOWNERS file once GitHub identities are known.
