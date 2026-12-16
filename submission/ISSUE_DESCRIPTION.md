# Issue #1 — Add Task Renaming

## Problem
Users can add, list, remove, and search tasks, but cannot correct a task name after it has been added.

## Proposed Improvement
Add `rename_task(tasks, old_task, new_task)` to rename the first exact match. Trim whitespace from the replacement name, reject an empty replacement, and return `False` when the old task does not exist.

## Acceptance Criteria
- Renaming an existing task updates the first matching item and returns `True`.
- A missing task returns `False` without changing the list.
- A replacement name containing only whitespace raises `ValueError`.
- A non-string replacement name raises `TypeError`.
- The complete test suite passes.

## Status
Implemented and tested successfully. The rename functionality is included in the project and its tests pass.
