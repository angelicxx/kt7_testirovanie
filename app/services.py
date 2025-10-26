from typing import List, Optional
from .models import Task
from .repositories import TaskRepository

class TaskService:
    def __init__(self, repo: TaskRepository):
        self.repo = repo

    def list_tasks(self) -> List[Task]:
        return self.repo.list_tasks()

    def add_task(self, title: str) -> Task:
        title = (title or "").strip()
        if not title:
            # Validation at service level
            raise ValueError("Title must not be empty")
        return self.repo.add_task(title)

    def toggle_done(self, task_id: int) -> Optional[Task]:
        return self.repo.toggle_done(task_id)

    def delete_task(self, task_id: int) -> bool:
        return self.repo.delete_task(task_id)
