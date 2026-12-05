# GitHub Guide — PC Doctor

Step-by-step instructions for using Git and GitHub on this project.
For branch rules and file ownership, see `docs/contribution.md`.

## 1. One-time setup

Install Git from https://git-scm.com/downloads, then in a terminal:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

You also need a GitHub account and to be added as a collaborator on the
repository by a team admin.

## 2. Clone the repository (once)

```bash
git clone https://github.com/Emmy-Elsawy/PC-Doctor.git
cd PC-Doctor
```

If the repo is private and you get an auth error, use a
[Personal Access Token](https://github.com/settings/tokens) as the password,
or install [GitHub CLI](https://cli.github.com/) and run `gh auth login`.

## 3. Get your files

```bash
git fetch origin
git checkout <your-branch>
git pull
```

Your branch (from `docs/contribution.md`):

| Person | Branch |
|---|---|
| Person 1 | `prolog/knowledge-base` |
| Person 2 | `prolog/inference-engine` |
| Person 3 | `prolog/interface` |
| Person 4 | `python/inference-engine` |
| Person 5 | `python/interface` |

## 4. Work on your files

- Only edit files you own (ownership table in `docs/contribution.md`).
- Before starting, make sure you're up to date:
  `git fetch origin && git rebase origin/develop`
- Run your tests before committing.

## 5. Save your work (commit)

```bash
git status                 # see what changed
git add Prolog/main.pl     # add specific files (or `git add .` for all)
git commit -m "Add question flow validation"
```

Commit messages: short, imperative, describe *why* (e.g.
`"Fix unknown symptom handling in diagnose/2"`).

## 6. Upload your work (push)

First time on your branch:

```bash
git push -u origin <your-branch>
```

After that, just:

```bash
git push
```

## 7. Submit your work (Pull Request)

Each person works on their own branch. All five people can work
simultaneously — nobody works directly on `main` or `develop`.

1. Go to https://github.com/Emmy-Elsawy/PC-Doctor
2. Click **Pull requests → New pull request**.
3. Set **base: `develop`** and **compare: your feature branch**.
4. Title + description: what you changed and which tests you ran.
5. Click **Create pull request**.

A reviewer will review your pull request and merge it into `develop`
once it's approved. Never merge unfinished work just to pass a gate —
only merge when the work is complete and tested.

## 8. Update your branch later

```bash
git fetch origin
git rebase origin/develop   # replay your commits on latest develop
# resolve conflicts if any, then:
git push --force-with-lease # safe force-push for YOUR feature branch only
```

Never force-push `main`, `develop`, or anyone else's branch.

## 9. Get the latest changes

```bash
git fetch origin
git pull
```

## Common problems

| Problem | Fix |
|---|---|
| `fatal: not a git repository` | Run commands inside the `PC-Doctor` folder |
| `rejected ... fetch first` | Run `git pull` then `git push` again |
| Merge conflict | Open the flagged files, fix the `<<<<<<<` markers, `git add <file>`, then `git rebase --continue` (or commit if merging) |
| `Permission denied` on push | You haven't been added as a collaborator — ask a team admin |
| Accidentally committed to wrong branch | `git reset --soft HEAD~1` to undo the commit, then switch branches and recommit |

## Quick reference

```bash
git status                 # what changed
git add <files>            # stage changes
git commit -m "message"    # save locally
git push                   # upload
git pull                   # download latest
git checkout <branch>      # switch branch
git checkout -b <branch>   # create + switch branch
```
