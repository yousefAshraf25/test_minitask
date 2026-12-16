# MiniTask Practical Submission

## Repository and Git evidence

- Starter file was committed in the existing repository history (`4c0f3e0`).
- Existing history includes multiple meaningful commits for task removal/counting, search, and tests.
- New feature branch: `feature/rename-task`.
- New feature commit: `feat: add task renaming with tests`.
- The branch is kept separate from `main`; the local PR simulation is not merged.
- See `submission/GIT_TRANSCRIPT.txt` for the final `git status` and `git log --oneline` output.

## Maintenance category examples

See `submission/MAINTENANCE_EXAMPLES.md`.

## Tests

Run the full suite:

```bash
python -m pytest -v
```

The suite covers empty, one-task, and three-task lists; normal, edge, and exception cases; a four-input parametrized search test; and a reusable fixture. The added rename-task tests cover successful renaming, a missing task, whitespace trimming, an empty replacement, and an invalid replacement type.

## Defect demonstration

The intentionally defective implementation is isolated under `defect_demo/before/`; it is not part of the main application. The same expected-count test fails before the correction and passes against the fixed copy under `defect_demo/after/`.

Run the demonstrations separately:

```bash
python -m pytest -v defect_demo/before/count_defect_check.py
python -m pytest -v defect_demo/after/count_defect_check.py
```

Saved outputs are `defect_demo/BEFORE_FIX_OUTPUT.txt` and `defect_demo/AFTER_FIX_OUTPUT.txt`. The complete updated suite output is saved in `submission/TEST_OUTPUT.txt`.

## Local Issue and Pull Request simulation

The uploaded repository has no configured Git remote. The issue, PR, and review are therefore provided as local submission artifacts, not claimed as live GitHub actions:

- `submission/ISSUE_DESCRIPTION.md`
- `submission/PR_DESCRIPTION.md`
- `submission/PR_REVIEW_COMMENTS.md`
- `submission/COLLABORATION_SIMULATION.md`
- `.github/ISSUE_TEMPLATE/improvement.md`
- `.github/PULL_REQUEST_TEMPLATE.md`

## Feature branch commands

```bash
git switch -c feature/rename-task
# implement rename_task and its tests
git add minitask.py test_minitask.py .gitignore
git commit -m "feat: add task renaming with tests"
```

## Branch diagram

```text
main
  |
  o  837f616 — existing completed MiniTask history
  |\
  | o  feature/rename-task — add task renaming with tests
  | o  add defect and collaboration evidence
  | o  finalize submission evidence
  | o  record final pytest results
```

## Feature branch commands

```bash
git switch -c feature/rename-task
git add minitask.py test_minitask.py .gitignore
git commit -m "feat: add task renaming with tests"
# Add the local issue, PR, defect evidence, and review artifacts.
git add .github defect_demo submission SUBMISSION.md README.md
git commit -m "docs: add defect and collaboration submission evidence"
```
