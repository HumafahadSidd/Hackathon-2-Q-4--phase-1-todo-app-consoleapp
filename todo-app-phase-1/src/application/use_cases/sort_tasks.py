"""
Use case for sorting tasks.
"""
from typing import List
from ...domain.entities.task import Task
from ..services.task_service import TaskService


class SortTasksUseCase:
    """Use case for sorting tasks."""
    
    def __init__(self, task_service: TaskService):
        """
        Initialize the use case.
        
        Args:
            task_service: The task service to use
        """
        self.task_service = task_service
    
    def execute(self, by: str = "created_date", ascending: bool = True) -> List[Task]:
        """
        Execute the use case to sort tasks.
        
        Args:
            by: The attribute to sort by ('name', 'priority', 'due_date', 'status', 'created_date')
            ascending: Whether to sort in ascending order (default True)
            
        Returns:
            A sorted list of tasks
        """
        return self.task_service.sort_tasks(by, ascending)