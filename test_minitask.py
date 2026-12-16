import pytest

from minitask import (
    add_task,
    complete_task,
    count_tasks,
    format_task_count,
    get_tasks,
    remove_task,
    rename_task,
    search_tasks,
)


@pytest.fixture
def sample_tasks():
    return ["Read book", "Write report", "Buy groceries"]


# Add task tests

def test_add_task_to_list():
    tasks = []
    assert add_task(tasks, "Study") == ["Study"]


def test_add_task_rejects_empty_name():
    with pytest.raises(ValueError, match="task cannot be empty"):
        add_task([], "   ")


def test_add_task_rejects_non_string_name():
    with pytest.raises(TypeError, match="task must be a string"):
        add_task([], 42)


# Get tasks tests

def test_get_tasks_returns_all_tasks(sample_tasks):
    assert get_tasks(sample_tasks) == [
        "Read book",
        "Write report",
        "Buy groceries",
    ]


def test_get_tasks_with_one_task():
    assert get_tasks(["Study"]) == ["Study"]


def test_get_tasks_with_empty_list():
    assert get_tasks([]) == []


# Remove task tests

def test_remove_existing_task(sample_tasks):
    assert remove_task(sample_tasks, "Write report") is True
    assert sample_tasks == ["Read book", "Buy groceries"]


def test_remove_missing_task(sample_tasks):
    before = sample_tasks.copy()

    assert remove_task(sample_tasks, "Missing") is False
    assert sample_tasks == before


# Count tasks tests

def test_count_tasks_with_empty_list():
    assert count_tasks([]) == 0


# Search task tests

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
    assert search_tasks(sample_tasks, query) == expected


# Rename task tests

def test_rename_existing_task(sample_tasks):
    assert rename_task(
        sample_tasks, "Write report", "Submit report"
    ) is True

    assert sample_tasks == [
        "Read book",
        "Submit report",
        "Buy groceries",
    ]


def test_rename_missing_task_does_not_change_list(sample_tasks):
    before = sample_tasks.copy()

    assert rename_task(sample_tasks, "Missing", "New task") is False
    assert sample_tasks == before


def test_rename_task_strips_new_name():
    tasks = ["Old task"]

    assert rename_task(tasks, "Old task", "  New task  ") is True
    assert tasks == ["New task"]


def test_rename_task_rejects_empty_new_name():
    with pytest.raises(ValueError, match="new_task cannot be empty"):
        rename_task(["Old task"], "Old task", "   ")


def test_rename_task_rejects_non_string_new_name():
    with pytest.raises(TypeError, match="new_task must be a string"):
        rename_task(["Old task"], "Old task", 123)


# Format task count tests

def test_format_task_count_empty_list():
    assert format_task_count([]) == "No tasks"


def test_format_task_count_one_task():
    assert format_task_count(["Study"]) == "1 task"


def test_format_task_count_multiple_tasks():
    assert format_task_count(["Study", "Read", "Write"]) == "3 tasks"


def test_format_task_count_rejects_invalid_input():
    with pytest.raises(TypeError, match="tasks must be a list"):
        format_task_count("Study")


# Complete task tests

def test_complete_existing_task(sample_tasks):
    assert complete_task(sample_tasks, "Read book") is True
    assert sample_tasks[0] == "[Done] Read book"


def test_complete_missing_task_does_not_change_list(sample_tasks):
    before = sample_tasks.copy()

    assert complete_task(sample_tasks, "Missing") is False
    assert sample_tasks == before


def test_complete_task_twice_does_not_duplicate_status():
    tasks = ["Read book"]

    assert complete_task(tasks, "Read book") is True
    assert complete_task(tasks, "[Done] Read book") is True

    assert tasks == ["[Done] Read book"]
