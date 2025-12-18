from dataclasses import dataclass


@dataclass
class Task:
    task_id: int
    cpu_cycles: float
    data_size: float
    deadline: float
