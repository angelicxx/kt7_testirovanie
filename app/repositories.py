import sqlite3
from typing import List, Optional, Iterable, Tuple
from .models import Task

class TaskRepository:
    def list_tasks(self) -> List[Task]:
        raise NotImplementedError
    def add_task(self, title: str) -> Task:
        raise NotImplementedError
    def toggle_done(self, task_id: int) -> Optional[Task]:
        raise NotImplementedError
    def delete_task(self, task_id: int) -> bool:
        raise NotImplementedError

class SQLiteTaskRepository(TaskRepository):
    def __init__(self, database_path=":memory:"):
        self.database_path = database_path

    def _connect(self):
        return sqlite3.connect(self.database_path)

    def init_db(self):
        with self._connect() as con:
            con.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)")

    def list_tasks(self) -> List[Task]:
        with self._connect() as con:
            cur = con.execute("SELECT id, title, done FROM tasks ORDER BY id")
            rows = cur.fetchall()
            return [Task(id=row[0], title=row[1], done=bool(row[2])) for row in rows]

    def add_task(self, title: str) -> Task:
        with self._connect() as con:
            cur = con.execute("INSERT INTO tasks (title, done) VALUES (?, 0)", (title,))
            task_id = cur.lastrowid
            return Task(id=task_id, title=title, done=False)

    def toggle_done(self, task_id: int) -> Optional[Task]:
        with self._connect() as con:
            cur = con.execute("SELECT id, title, done FROM tasks WHERE id = ?", (task_id,))
            row = cur.fetchone()
            if not row:
                return None
            new_done = 0 if row[2] else 1
            con.execute("UPDATE tasks SET done = ? WHERE id = ?", (new_done, task_id))
            return Task(id=row[0], title=row[1], done=bool(new_done))

    def delete_task(self, task_id: int) -> bool:
        with self._connect() as con:
            cur = con.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            return cur.rowcount > 0
