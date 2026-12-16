"""Isolated intentionally defective copy for the defect demonstration."""

def count_tasks(tasks):
    """Defect: incorrectly reports one extra task."""
    return len(tasks) + 1
