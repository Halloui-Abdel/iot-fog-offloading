import csv
from src.task import Task
from src.iot_device import IoTDevice
from src.fog_node import FogNode
from src.offloading_strategy import OffloadingStrategy


class Simulator:
    def __init__(self):
        self.device = IoTDevice(device_id=1, cpu_frequency=1e6, energy_per_cycle=1e-9)
        self.fog = FogNode(node_id=1, cpu_frequency=5e6, bandwidth=1e6)
        self.strategy = OffloadingStrategy()

    def run(self, tasks: list[Task], output_path: str) -> None:
        with open(output_path, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["task_id", "execution_location", "latency", "energy"])

            for task in tasks:
                decision = self.strategy.decide(task, self.device, self.fog)

                if decision == "local":
                    latency, energy = self.device.execute_locally(task)
                else:
                    latency = self.fog.execute_task(task)
                    energy = 0.0

                writer.writerow([task.task_id, decision, latency, energy])
