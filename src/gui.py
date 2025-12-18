import tkinter as tk
from tkinter import ttk, messagebox

from src.task import Task
from src.simulator import Simulator


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("IoT–Fog Task Offloading Simulator")
        self.root.geometry("480x260")
        self.root.resizable(False, False)

        self.simulator = Simulator()
        self._build_ui()

    def _build_ui(self):
        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(
            frame,
            text="IoT Task Offloading Simulator",
            font=("Segoe UI", 15, "bold"),
        ).pack(pady=10)

        ttk.Label(frame, text="Number of Tasks").pack(anchor="w")
        self.task_entry = ttk.Entry(frame)
        self.task_entry.pack(fill="x", pady=5)

        ttk.Button(
            frame,
            text="Run Simulation",
            command=self.run_simulation,
        ).pack(pady=20)

    def run_simulation(self):
        try:
            n = int(self.task_entry.get())
            if n <= 0:
                raise ValueError

            tasks = [
                Task(
                    task_id=i + 1,
                    cpu_cycles=2e6,
                    data_size=500_000,
                    deadline=1.0,
                )
                for i in range(n)
            ]

            self.simulator.run(tasks)

            messagebox.showinfo(
                "Success",
                "Simulation completed.\nResults saved to SQLite database.",
            )

        except ValueError:
            messagebox.showerror(
                "Input Error",
                "Please enter a valid positive integer.",
            )


def launch_gui():
    root = tk.Tk()
    App(root)
    root.mainloop()
