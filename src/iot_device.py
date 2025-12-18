from src.task import Task


class IoTDevice:
    def __init__(self, device_id: int, cpu_frequency: float, energy_per_cycle: float):
        self.device_id = device_id
        self.cpu_frequency = cpu_frequency
        self.energy_per_cycle = energy_per_cycle

    def execute_locally(self, task: Task) -> tuple[float, float]:
        execution_time = task.cpu_cycles / self.cpu_frequency
        energy_consumption = task.cpu_cycles * self.energy_per_cycle
        return execution_time, energy_consumption
