from minitask_defect import count_tasks


def test_count_tasks_returns_actual_number():
    assert count_tasks(["Study", "Read"]) == 2
