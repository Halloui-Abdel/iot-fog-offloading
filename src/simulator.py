from src.task import Task
from src.iot_device import IoTDevice
from src.fog_node import FogNode
from src.offloading_strategy import OffloadingStrategy
from src.database import Database
from src.csv_manager import CSVManager


class Simulator:
    def __init__(self):
        self.device = IoTDevice(cpu_frequency=1e6, energy_per_cycle=1e-9)
        self.fog = FogNode(cpu_frequency=5e6, bandwidth=1e6)
        self.strategy = OffloadingStrategy()
        self.database = Database()
        self.csv = CSVManager()

    def run(self, tasks: list[Task]) -> None:
        self.database.clear()
        self.csv.write_header()

        for task in tasks:
            decision = self.strategy.decide(task, self.device)

            if decision == "local":
                latency, energy = self.device.execute_locally(task)
            else:
                latency = self.fog.execute(task)
                energy = 0.0

            # Save to SQL
            self.database.insert_result(
                task.task_id,
                decision,
                latency,
                energy,
            )

            # Save to CSV
            self.csv.append_row(
                task.task_id,
                decision,
                latency,
                energy,
            )
