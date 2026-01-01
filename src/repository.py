from typing import List, Optional
from uuid import UUID
from src.models import Task

class TaskRepository:
    """Manages the storage and retrieval of Task objects in memory."""
    def __init__(self):
        """Initializes the repository with an empty list of tasks."""
        self._tasks: List[Task] = []

    def add(self, task: Task) -> None:
        """Adds a new task to the repository."""
        self._tasks.append(task)

    def get_all(self) -> List[Task]:
        """Returns all tasks currently in the repository."""
        return self._tasks

    def get_by_id(self, task_id: UUID) -> Optional[Task]:
        """Returns a task by its ID, or None if not found."""
        return next((task for task in self._tasks if task.id == task_id), None)

    def update(self, updated_task: Task) -> None:
        """Updates an existing task in the repository. Assumes task.id is unchanged."""
        for i, task in enumerate(self._tasks):
            if task.id == updated_task.id:
                self._tasks[i] = updated_task
                return

    def delete(self, task_id: UUID) -> bool:
        """Deletes a task by its ID. Returns True if deleted, False otherwise."""
        initial_len = len(self._tasks)
        self._tasks = [task for task in self._tasks if task.id != task_id]
        return len(self._tasks) < initial_len
