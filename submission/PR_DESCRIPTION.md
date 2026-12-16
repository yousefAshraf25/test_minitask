# Pull Request — Add task renaming

## Summary
Adds `rename_task()` so users can correct an existing task name without removing and re-adding the task.

## Related issue
Closes #1 — Add task renaming.

## Changes
- Added input validation for the task list and task names.
- Added first-match rename behavior.
- Added tests for successful rename, missing task, whitespace trimming, empty replacement, and invalid replacement type.
- Updated `.gitignore` to exclude local virtual environments.

## Validation
`python -m pytest -v` — 18 passed.

## Review focus
Please check that a missing task does not mutate the list and invalid replacement names are rejected.
