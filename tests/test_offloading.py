from src.task import Task
from src.iot_device import IoTDevice
from src.fog_node import FogNode
from src.offloading_strategy import OffloadingStrategy



def test_offloading_decision():
    device = IoTDevice(1, 1e3, 1e-9)
    fog = FogNode(1, 1e6, 1e6)
    task = Task(1, 1e6, 1000, 0.1)

    strategy = OffloadingStrategy()
    decision = strategy.decide(task, device, fog)

    assert decision in ["local", "fog"]
