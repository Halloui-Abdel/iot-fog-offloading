from src.task import Task
from src.iot_device import IoTDevice
from src.fog_node import FogNode


class OffloadingStrategy:
    def decide(
        self,
        task: Task,
        device: IoTDevice,
        fog: FogNode,
    ) -> str:
        local_latency, _ = device.execute_locally(task)
        return "fog" if local_latency > task.deadline else "local"
