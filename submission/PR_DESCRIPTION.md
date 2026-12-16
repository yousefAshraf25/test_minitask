# Pull Request Descriptions — MiniTask

## PR #1 — Add Readable Task Count Display

### Summary
Adds `format_task_count()` to display the number of tasks in a clear and readable format.

### Changes
- Displays "No tasks" when the list is empty.
- Displays "1 task" when there is one task.
- Displays the correct plural form for multiple tasks.
- Added tests for normal and invalid inputs.

### Validation
All 22 tests passed at the time of this pull request.

### Expected Result
Users can see the number of tasks in a clear, readable format.

---

## PR #2 — Add Task Completion Status

### Summary
Adds `complete_task()` to allow users to mark existing tasks as completed.

### Changes
- Added a `[Done]` label to completed tasks.
- Returns `True` when an existing task is successfully marked.
- Returns `False` when the task does not exist.
- Prevents duplicate completion labels.
- Added tests for successful completion, missing tasks, and repeated completion.

### Validation
Ran:

`python -m pytest -v --ignore=.\submission\TEST_OUTPUT.txt`

**25 tests passed successfully.**

### Expected Result
Users can identify completed tasks while keeping them in the task list.

---

## Conclusion
Both pull requests demonstrate feature development using Git branches, commits, automated testing, and GitHub pull requests.