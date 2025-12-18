import os
from src.task import Task
from src.simulator import Simulator



def test_simulator_creates_output():
    simulator = Simulator()
    tasks = [Task(1, 1e6, 1000, 1.0)]
    output = "data/test_results.csv"

    simulator.run(tasks, output)

    assert os.path.exists(output)
