"""
Use case for listing tasks.
"""
from typing import List
from ...domain.entities.task import Task
from ..services.task_service import TaskService


class ListTasksUseCase:
    """Use case for listing all tasks."""
    
    def __init__(self, task_service: TaskService):
        """
        Initialize the use case.
        
        Args:
            task_service: The task service to use
        """
        self.task_service = task_service
    
    def execute(self) -> List[Task]:
        """
        Execute the use case to list all tasks.
        
        Returns:
            A list of all tasks
        """
        return self.task_service.get_all_tasks()