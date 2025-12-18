from src.task import Task


class FogNode:
    def __init__(self, node_id: int, cpu_frequency: float, bandwidth: float):
        self.node_id = node_id
        self.cpu_frequency = cpu_frequency
        self.bandwidth = bandwidth

    def execute_task(self, task: Task) -> float:
        transmission_delay = task.data_size / self.bandwidth
        execution_delay = task.cpu_cycles / self.cpu_frequency
        return transmission_delay + execution_delay
