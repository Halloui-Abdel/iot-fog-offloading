from src.task import Task


def test_task_creation():
    task = Task(1, 1000, 500, 1.0)
    assert task.task_id == 1
