from src.repository import TaskRepository # This import will be needed later
from src.models import Task # This import will be needed later
from typing import List, Optional
from uuid import UUID

class TaskService:
    """Provides business logic for managing tasks."""
    def __init__(self, repository: TaskRepository):
        """
        Initializes the TaskService with a TaskRepository.
        Args:
            repository: The repository to use for task data.
        """
        self._repository = repository

    def create_task(self, title: str, description: str) -> Task:
        """
        Creates a new task and adds it to the repository.
        Args:
            title: The title of the task.
            description: The description of the task.
        Returns:
            The newly created Task object.
        Raises:
            ValueError: If the title is empty.
        """
        if not title:
            raise ValueError("Task title cannot be empty.")
        task = Task(title=title, description=description)
        self._repository.add(task)
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieves all tasks from the repository.
        Returns:
            A list of all Task objects.
        """
        return self._repository.get_all()

    def update_task(self, task_id: UUID, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Updates an existing task's title and/or description.
        Args:
            task_id: The ID of the task to update.
            title: The new title for the task (optional).
            description: The new description for the task (optional).
        Returns:
            The updated Task object, or None if the task was not found.
        Raises:
            ValueError: If the new title is empty.
        """
        task = self._repository.get_by_id(task_id)
        if not task:
            return None

        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty.")
            task.title = title.strip()
        if description is not None:
            task.description = description.strip() if description else ""

        self._repository.update(task)
        return task

    def delete_task(self, task_id: UUID) -> bool:
        """
        Deletes a task from the repository by its ID.
        Args:
            task_id: The ID of the task to delete.
        Returns:
            True if the task was deleted, False if not found.
        """
        return self._repository.delete(task_id)

    def toggle_task_status(self, task_id: UUID) -> Optional[Task]:
        """
        Toggles the completion status of a task.
        Args:
            task_id: The ID of the task to toggle.
        Returns:
            The updated Task object, or None if the task was not found.
        """
        task = self._repository.get_by_id(task_id)
        if not task:
            return None
        task.completed = not task.completed
        self._repository.update(task)
        return task
