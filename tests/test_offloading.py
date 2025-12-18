from src.task import Task
from src.iot_device import IoTDevice
from src.offloading_strategy import OffloadingStrategy


def test_decision():
    device = IoTDevice(1e3, 1e-9)
    task = Task(1, 1e6, 1000, 0.1)

    strategy = OffloadingStrategy()
    decision = strategy.decide(task, device)

    assert decision in ["local", "fog"]
