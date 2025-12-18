from src.task import Task
from src.simulator import Simulator



def main():
    tasks = [
        Task(task_id=1, cpu_cycles=2e6, data_size=500_000, deadline=1.0),
        Task(task_id=2, cpu_cycles=5e6, data_size=1_000_000, deadline=0.5),
        Task(task_id=3, cpu_cycles=1e6, data_size=200_000, deadline=2.0),
    ]

    simulator = Simulator()
    simulator.run(tasks, output_path="data/results.csv")

    print("Simulation complete. Results saved to data/results.csv")


if __name__ == "__main__":
    main()
