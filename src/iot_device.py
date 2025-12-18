from src.task import Task


class IoTDevice:
    def __init__(self, cpu_frequency: float, energy_per_cycle: float):
        self.cpu_frequency = cpu_frequency
        self.energy_per_cycle = energy_per_cycle

    def execute_locally(self, task: Task) -> tuple[float, float]:
        latency = task.cpu_cycles / self.cpu_frequency
        energy = task.cpu_cycles * self.energy_per_cycle
        return latency, energy
