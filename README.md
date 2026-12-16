# MiniTask

MiniTask is a small in-memory task manager written in Python. It allows users to add, view, search, count, rename, remove, and complete tasks.

## Features

- **Add tasks:** Add new tasks while rejecting empty or whitespace-only names.
- **List tasks:** Display tasks without exposing the original list to accidental modification.
- **Remove tasks:** Remove the first exact matching task.
- **Search tasks:** Search for task names without case sensitivity.
- **Count tasks:** Count the total number of tasks.
- **Readable task count:** Display task counts as "No tasks", "1 task", or "N tasks".
- **Rename tasks:** Rename the first exact matching task with input validation.
- **Complete tasks:** Mark existing tasks as completed using a `[Done]` label.

## Technologies

- Python
- pytest
- Git and GitHub

## Run the Project

Make sure Python is installed.

The project provides functions in `minitask.py` that can be imported into a Python program.

## Run the Tests

Install pytest if needed:

```bash
python -m pip install pytest
```

Run the test suite:

```bash
python -m pytest -v --ignore=./submission/TEST_OUTPUT.txt
```

The tests cover normal cases, edge cases, exceptions, parametrized search inputs, and task management features.

## Example

```python
from minitask import (
    add_task,
    get_tasks,
    search_tasks,
    format_task_count,
    complete_task
)

tasks = []

add_task(tasks, "Finish assignment")
print(get_tasks(tasks))
print(search_tasks(tasks, "ASSIGN"))
print(format_task_count(tasks))

complete_task(tasks, "Finish assignment")
print(get_tasks(tasks))
```

## Repository

GitHub: https://github.com/yousefAshraf25/test_minitask

## Pull Requests

The project demonstrates feature development and collaboration through three merged pull requests:

- PR #1: Add readable task count display.
- PR #2: Add task completion status.
- PR #3: Update submission evidence and tests.

## Important Note

Tasks are stored in memory only. They are not saved after the program exits.