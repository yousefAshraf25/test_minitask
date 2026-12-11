# MiniTask Practical Submission

## Git branch diagram

```text
main
  |
  o  Initial commit: add MiniTask starter file
  |
  o  feat: add task removal and counting
  |\
  | o  feature/task-search: feat: add case-insensitive task search
  |/
  o  merge: integrate task search feature
  |
  o  test: add requirement-based unit tests and project guide
  |
  o  chore: ignore Python cache files
  |
  o  test: cover listing a single task
```

## Branch commands used

```bash
git switch -c feature/task-search
# implement case-insensitive task search
git add minitask.py
git commit -m "feat: add case-insensitive task search"
git switch main
git merge feature/task-search
```

## Test files

- `test_minitask.py` contains requirement-labelled tests.
- It covers empty, one-task, and three-task lists.
- It includes normal, edge, and exception cases.
- It includes a four-input parametrized search test and a reusable `sample_tasks` fixture.

## Test command and result

Command:

```bash
python -m pytest -v
```

Latest result before this documentation-only commit: **13 passed**.

## Git verification transcript

The repository's final status and commit history are recorded in `git_status_and_log.txt`.
