# MiniTask Practical Submission

## Repository and Git Evidence

**GitHub Repository:** https://github.com/yousefAshraf25/test_minitask

- The starter project is included in the Git history.
- The repository contains meaningful commits for adding, removing, counting, searching, renaming, and completing tasks.
- Feature branches used:
  - `feature/task-search`
  - `feature/rename-task`
  - `feature/task-count-display`
  - `feature/task-completion-status`
- The task-renaming feature was developed and merged into `main`.
- PR #1: Add readable task count display — successfully merged.
- PR #2: Add task completion status — successfully merged.
- Latest merge commit: `ac7cc37`.
- The working tree is clean, and `main` is synchronized with `origin/main`.

See `submission/GIT_TRANSCRIPT.txt` for Git evidence.

## Maintenance Category Examples

See `submission/MAINTENANCE_EXAMPLES.md` for examples of maintenance categories, requested changes, risks, and verification activities.

## Tests

Run the complete test suite:

```bash
python -m pytest -v --ignore=./submission/TEST_OUTPUT.txt
```

**Latest previously confirmed result: 25 passed.**

The tests cover:
- Empty, one-task, and multiple-task lists.
- Normal, edge, and exception cases.
- A four-input parametrized search test.
- A reusable `sample_tasks` fixture.
- Task renaming and validation.
- Task counting and readable task-count formatting.
- Task completion status.

## Defect Demonstration

The intentionally defective implementation is isolated under `defect_demo/`. It is not part of the main application.

The expected-count test demonstrates the failure before correction and passes against the fixed implementation.

Run the demonstrations separately:

```bash
python -m pytest -v defect_demo/before/count_defect_check.py
python -m pytest -v defect_demo/after/count_defect_check.py
```

See the defect demonstration output files and `submission/TEST_OUTPUT.txt`, if they are present in the repository.

## GitHub Issues and Pull Requests

The project uses GitHub for feature development and pull requests.

- PR #1 — Add readable task count display: merged.
- PR #2 — Add task completion status: merged.

The files `ISSUE_DESCRIPTION.md` and `PR_REVIEW_COMMENTS.md` provide supporting documentation and examples. Local review examples should not be described as actual online reviews unless they were posted on GitHub.

## Feature Branch Commands

```bash
git switch -c feature/rename-task
git add minitask.py test_minitask.py .gitignore
git commit -m "feat: add task renaming with tests"
git switch main
git merge feature/rename-task
```

The same feature-branch workflow was used for other features.

## Branch Diagram

```text
main
  |
  o Existing MiniTask history
  |
  o Merge: feature/task-search
  |
  o Merge: feature/rename-task
  |
  o Merge: PR #1 - task count display
  |
  o Merge: PR #2 - task completion status
  |
  o ac7cc37 — Latest merge commit
```

## Final Verification

- Current branch: `main`
- Remote: `origin/main`
- Working tree: clean
- PR #1: merged
- PR #2: merged
- Latest previously confirmed test result: 25 passed
