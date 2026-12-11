from pathlib import Path
from src.db import DEFAULT_DB_PATH, get_connection, init_db


class TaskRepository:
    def __init__(self, db_path: Path = DEFAULT_DB_PATH) -> None:
        self.db_path = db_path
        init_db(self.db_path)

    def add_task(self, title: str) -> dict:
        cleaned = title.strip()
        if not cleaned:
            raise ValueError("Название задачи не может быть пустым.")

        with get_connection(self.db_path) as conn:
            cursor = conn.execute(
                "INSERT INTO tasks (title) VALUES (?)",
                (cleaned,),
            )
            conn.commit()
            task_id = cursor.lastrowid
            row = conn.execute(
                "SELECT id, title, done, created_at FROM tasks WHERE id = ?",
                (task_id,),
            ).fetchone()
            return dict(row)

    def list_tasks(self) -> list[dict]:
        with get_connection(self.db_path) as conn:
            rows = conn.execute(
                "SELECT id, title, done, created_at FROM tasks ORDER BY id ASC"
            ).fetchall()
            return [dict(r) for r in rows]

    def mark_done(self, task_id: int) -> bool:
        with get_connection(self.db_path) as conn:
            cursor = conn.execute(
                "UPDATE tasks SET done = 1 WHERE id = ?",
                (task_id,),
            )
            conn.commit()
            return cursor.rowcount > 0