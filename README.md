# MiniTask

MiniTask is a small in-memory task manager written in Python.

## Features

- Add a task (empty and whitespace-only names are rejected).
- List tasks without exposing the original list to accidental mutation.
- Remove the first exact task match.
- Search task names without case sensitivity.
- Count tasks.
- Rename an existing task (first exact match), with validation.

## Run the tests

Install pytest if needed, then run:

```bash
python -m pytest -v
```

## Example

```python
from minitask import add_task, get_tasks, search_tasks

tasks = []
add_task(tasks, "Finish assignment")
print(get_tasks(tasks))
print(search_tasks(tasks, "ASSIGN"))
```

Tasks are stored in memory only; they are not saved after the program exits.
