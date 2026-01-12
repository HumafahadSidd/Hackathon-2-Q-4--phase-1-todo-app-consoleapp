"""
In-memory task repository implementation.
"""
from typing import List, Optional
from ...domain.repositories.task_repository import TaskRepository
from ...domain.entities.task import Task
from ...domain.entities.task_list import TaskList


class InMemoryTaskRepository(TaskRepository):
    """In-memory implementation of the task repository."""
    
    def __init__(self):
        """Initialize the in-memory repository."""
        self._task_list = TaskList()
    
    def add_task(self, task: Task) -> Task:
        """
        Add a task to the repository.
        
        Args:
            task: The task to add
            
        Returns:
            The added task
        """
        return self._task_list.add_task(task)
    
    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Get a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The task if found, None otherwise
        """
        return self._task_list.get_task(task_id)
    
    def update_task(self, task_id: str, updated_task: Task) -> Optional[Task]:
        """
        Update an existing task.
        
        Args:
            task_id: The ID of the task to update
            updated_task: The updated task object
            
        Returns:
            The updated task if successful, None otherwise
        """
        # Remove the old task
        if not self._task_list.remove_task(task_id):
            return None
        
        # Add the updated task
        return self._task_list.add_task(updated_task)
    
    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False otherwise
        """
        return self._task_list.remove_task(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the repository.
        
        Returns:
            A list of all tasks
        """
        return self._task_list.get_all_tasks()