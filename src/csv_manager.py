import csv
from pathlib import Path


class CSVManager:
    def __init__(self, file_path: str = "data/results.csv"):
        Path("data").mkdir(exist_ok=True)
        self.file_path = file_path

    def write_header(self):
        with open(self.file_path, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(
                ["task_id", "execution_location", "latency", "energy"]
            )

    def append_row(self, task_id, location, latency, energy):
        with open(self.file_path, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(
                [task_id, location, latency, energy]
            )
