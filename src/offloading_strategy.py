from src.task import Task
from src.iot_device import IoTDevice


class OffloadingStrategy:
    def decide(self, task: Task, device: IoTDevice) -> str:
        local_latency, _ = device.execute_locally(task)
        return "fog" if local_latency > task.deadline else "local"
