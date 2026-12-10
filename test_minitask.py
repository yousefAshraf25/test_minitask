"""Requirement-based tests for MiniTask."""

import pytest

from minitask import add_task, count_tasks, get_tasks, remove_task, search_tasks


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
