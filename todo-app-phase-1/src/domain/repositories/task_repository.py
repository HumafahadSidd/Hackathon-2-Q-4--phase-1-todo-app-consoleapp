"""
Task repository interface defining the contract for task storage operations.
"""
from abc import ABC, abstractmethod
from typing import List, Optional
from ..entities.task import Task


class TaskRepository(ABC):
    """Abstract base class for task repository implementations."""
    
    @abstractmethod
    def add_task(self, task: Task) -> Task:
        """
        Add a task to the repository.
        
        Args:
            task: The task to add
            
        Returns:
            The added task
        """
        pass
    
    @abstractmethod
    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Get a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The task if found, None otherwise
        """
        pass
    
    @abstractmethod
    def update_task(self, task_id: str, task: Task) -> Optional[Task]:
        """
        Update an existing task.
        
        Args:
            task_id: The ID of the task to update
            task: The updated task object
            
        Returns:
            The updated task if successful, None otherwise
        """
        pass
    
    @abstractmethod
    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False otherwise
        """
        pass
    
    @abstractmethod
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the repository.
        
        Returns:
            A list of all tasks
        """
        pass