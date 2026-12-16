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
