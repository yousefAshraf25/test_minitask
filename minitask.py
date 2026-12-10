"""Starter file for the MiniTask task manager."""


def add_task(tasks, task):
    """Add a non-empty task and return the updated list."""
    if not isinstance(tasks, list):
        raise TypeError("tasks must be a list")
    if not isinstance(task, str):
        raise TypeError("task must be a string")
    task = task.strip()
    if not task:
        raise ValueError("task cannot be empty")
    tasks.append(task)
    return tasks


def get_tasks(tasks):
    """Return a copy of the current tasks."""
    if not isinstance(tasks, list):
        raise TypeError("tasks must be a list")
    return tasks.copy()
