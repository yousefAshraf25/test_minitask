"""Requirement-based tests for MiniTask."""

import pytest

from minitask import add_task, count_tasks, get_tasks, remove_task, rename_task, search_tasks


@pytest.fixture
def sample_tasks():
    """Provide a fresh task list for each test that requests it."""
    return ["Read book", "Write report", "Buy groceries"]


# Normal cases

def test_add_task_to_list():
    """REQ-ADD-01: A valid task is appended to the list."""
    tasks = []
    assert add_task(tasks, "Study") == ["Study"]


def test_get_tasks_returns_all_tasks(sample_tasks):
    """REQ-LIST-01: Listing returns every stored task in order."""
    assert get_tasks(sample_tasks) == ["Read book", "Write report", "Buy groceries"]


def test_get_tasks_with_one_task():
    """REQ-LIST-03: Listing a one-task list returns that task."""
    assert get_tasks(["Study"]) == ["Study"]


def test_remove_existing_task(sample_tasks):
    """REQ-REMOVE-01: Removing an existing task returns True and removes it."""
    assert remove_task(sample_tasks, "Write report") is True
    assert sample_tasks == ["Read book", "Buy groceries"]


# Edge cases

def test_get_tasks_with_empty_list():
    """REQ-LIST-02: Listing an empty task list returns an empty list."""
    assert get_tasks([]) == []


def test_remove_missing_task(sample_tasks):
    """REQ-REMOVE-02: Removing a missing task returns False without changing the list."""
    before = sample_tasks.copy()
    assert remove_task(sample_tasks, "Missing") is False
    assert sample_tasks == before


def test_count_tasks_with_empty_list():
    """REQ-COUNT-01: Counting an empty list returns zero."""
    assert count_tasks([]) == 0


# Exception cases

def test_add_task_rejects_empty_name():
    """REQ-ADD-02: An empty or whitespace-only task raises ValueError."""
    with pytest.raises(ValueError, match="task cannot be empty"):
        add_task([], "   ")


def test_add_task_rejects_non_string_name():
    """REQ-ADD-03: A non-string task name raises TypeError."""
    with pytest.raises(TypeError, match="task must be a string"):
        add_task([], 42)


# Parametrized tests: four inputs exercise matching and non-matching queries.
@pytest.mark.parametrize(
    ("query", "expected"),
    [
        ("book", ["Read book"]),
        ("REPORT", ["Write report"]),
        ("buy", ["Buy groceries"]),
        ("missing", []),
    ],
)
def test_search_tasks_parametrized(sample_tasks, query, expected):
    """REQ-SEARCH-01: Search is case-insensitive and returns matching tasks only."""
    assert search_tasks(sample_tasks, query) == expected


# Rename-task improvement tests

def test_rename_existing_task(sample_tasks):
    """REQ-RENAME-01: Renaming an existing task updates its first match."""
    assert rename_task(sample_tasks, "Write report", "Submit report") is True
    assert sample_tasks == ["Read book", "Submit report", "Buy groceries"]


def test_rename_missing_task_does_not_change_list(sample_tasks):
    """REQ-RENAME-02: Renaming a missing task returns False without mutation."""
    before = sample_tasks.copy()
    assert rename_task(sample_tasks, "Missing", "New task") is False
    assert sample_tasks == before


def test_rename_task_strips_new_name():
    """REQ-RENAME-03: A renamed task is stored without surrounding whitespace."""
    tasks = ["Old task"]
    assert rename_task(tasks, "Old task", "  New task  ") is True
    assert tasks == ["New task"]


def test_rename_task_rejects_empty_new_name():
    """REQ-RENAME-04: An empty replacement name raises ValueError."""
    with pytest.raises(ValueError, match="new_task cannot be empty"):
        rename_task(["Old task"], "Old task", "   ")


def test_rename_task_rejects_non_string_new_name():
    """REQ-RENAME-05: A non-string replacement name raises TypeError."""
    with pytest.raises(TypeError, match="new_task must be a string"):
        rename_task(["Old task"], "Old task", 123)
