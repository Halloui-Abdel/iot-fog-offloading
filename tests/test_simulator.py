from src.task import Task
from src.simulator import Simulator


def test_simulator_runs():
    simulator = Simulator()
    tasks = [Task(1, 1e6, 1000, 1.0)]

    simulator.run(tasks)
    assert True
