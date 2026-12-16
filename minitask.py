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


def remove_task(tasks, task):
    """Remove the first exact match; return True if it was found."""
    if not isinstance(tasks, list):
        raise TypeError("tasks must be a list")
    if not isinstance(task, str):
        raise TypeError("task must be a string")

    try:
        tasks.remove(task)
        return True
    except ValueError:
        return False


def count_tasks(tasks):
    """Return the number of tasks."""
    if not isinstance(tasks, list):
        raise TypeError("tasks must be a list")
    return len(tasks)


def format_task_count(tasks):
    """Return a readable message describing the number of tasks."""
    total = count_tasks(tasks)

    if total == 0:
        return "No tasks"
    if total == 1:
        return "1 task"
    return f"{total} tasks"


def search_tasks(tasks, query):
    """Return tasks containing query, ignoring letter case."""
    if not isinstance(tasks, list):
        raise TypeError("tasks must be a list")
    if not isinstance(query, str):
        raise TypeError("query must be a string")

    query = query.strip()
    if not query:
        raise ValueError("query cannot be empty")

    return [
        task for task in tasks
        if query.casefold() in task.casefold()
    ]


def rename_task(tasks, old_task, new_task):
    """Rename the first exact task match; return True if it was found."""
    if not isinstance(tasks, list):
        raise TypeError("tasks must be a list")
    if not isinstance(old_task, str):
        raise TypeError("old_task must be a string")
    if not isinstance(new_task, str):
        raise TypeError("new_task must be a string")

    new_task = new_task.strip()
    if not new_task:
        raise ValueError("new_task cannot be empty")

    try:
        index = tasks.index(old_task)
    except ValueError:
        return False

    tasks[index] = new_task
    return True


def complete_task(tasks, task):
    """Mark a task as completed by adding a [Done] label."""
    if not isinstance(tasks, list):
        raise TypeError("tasks must be a list")
    if not isinstance(task, str):
        raise TypeError("task must be a string")

    try:
        index = tasks.index(task)
    except ValueError:
        return False

    if not tasks[index].startswith("[Done] "):
        tasks[index] = f"[Done] {tasks[index]}"

    return True
