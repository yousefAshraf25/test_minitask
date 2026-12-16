# MiniTask Practical Submission

## Repository and Git Evidence

- The starter project is included in the Git history.
- The repository contains meaningful commits for adding, removing, counting, searching, and renaming tasks.
- Feature branches used:
  - `feature/task-search`
  - `feature/rename-task`
- The rename feature was developed and tested on its feature branch, then successfully merged into `main`.
- The final merge commit is `9d7c8e0`.
- The working tree is clean.
- See `submission/GIT_TRANSCRIPT.txt` for Git verification evidence.

## Maintenance Category Examples

See `submission/MAINTENANCE_EXAMPLES.md` for examples of requested changes, risks, and verification activities.

## Tests

Run the complete test suite:

```bash
python -m pytest -v
```

**Latest result: 18 passed.**

The tests cover:
- Empty, one-task, and multiple-task lists.
- Normal, edge, and exception cases.
- A four-input parametrized search test.
- A reusable `sample_tasks` fixture.
- Task renaming, including successful renaming, missing tasks, whitespace trimming, empty replacement names, and invalid replacement types.

## Defect Demonstration

The intentionally defective implementation is isolated under `defect_demo/before/`. It is not part of the main application.

The expected-count test demonstrates the failure before correction and passes against the fixed implementation under `defect_demo/after/`.

Run the demonstrations separately:

```bash
python -m pytest -v defect_demo/before/count_defect_check.py
python -m pytest -v defect_demo/after/count_defect_check.py
```

See:
- `defect_demo/BEFORE_FIX_OUTPUT.txt`
- `defect_demo/AFTER_FIX_OUTPUT.txt`
- `submission/TEST_OUTPUT.txt`

## Local Issue and Pull Request Simulation

The repository has no configured Git remote. Therefore, the issue, pull request, and review are documented as local submission artifacts rather than live GitHub actions.

Evidence files:

- `submission/ISSUE_DESCRIPTION.md`
- `submission/PR_DESCRIPTION.md`
- `submission/PR_REVIEW_COMMENTS.md`
- `submission/COLLABORATION_SIMULATION.md`
- `.github/ISSUE_TEMPLATE/improvement.md`
- `.github/PULL_REQUEST_TEMPLATE.md`

## Feature Branch Commands

```bash
git switch -c feature/rename-task
git add minitask.py test_minitask.py .gitignore
git commit -m "feat: add task renaming with tests"
git switch main
git merge feature/rename-task
```

## Branch Diagram

```text
main
  |
  o  Existing MiniTask history
  |
  o  Merge: feature/task-search
  |
  o  Existing tests and documentation
  |\
  | o  feature/rename-task
  | o  feat: add task renaming with tests
  |/
  o  9d7c8e0 — Merge branch 'feature/rename-task'
  |
  o  Final verified main branch
```

## Final Verification

- Branch: `main`
- Working tree: clean
- Test result: 18 passed
- Rename feature: merged successfully
