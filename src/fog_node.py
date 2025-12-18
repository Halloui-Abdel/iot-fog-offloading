from src.task import Task


class FogNode:
    def __init__(self, cpu_frequency: float, bandwidth: float):
        self.cpu_frequency = cpu_frequency
        self.bandwidth = bandwidth

    def execute(self, task: Task) -> float:
        transmission_delay = task.data_size / self.bandwidth
        execution_delay = task.cpu_cycles / self.cpu_frequency
        return transmission_delay + execution_delay
