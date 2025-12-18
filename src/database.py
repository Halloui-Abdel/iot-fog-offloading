import sqlite3
from pathlib import Path


class Database:
    def __init__(self, db_path: str = "data/results.db"):
        Path("data").mkdir(exist_ok=True)
        self.db_path = db_path
        self._create_table()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _create_table(self):
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    task_id INTEGER,
                    execution_location TEXT,
                    latency REAL,
                    energy REAL
                )
                """
            )
            conn.commit()

    def clear(self):
        with self._connect() as conn:
            conn.execute("DELETE FROM results")
            conn.commit()

    def insert_result(self, task_id, location, latency, energy):
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO results (task_id, execution_location, latency, energy)
                VALUES (?, ?, ?, ?)
                """,
                (task_id, location, latency, energy),
            )
            conn.commit()
