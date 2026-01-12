"""
Use case for deleting a task.
"""
from ...domain.entities.task import Task
from ..services.task_service import TaskService


class DeleteTaskUseCase:
    """Use case for deleting a task."""
    
    def __init__(self, task_service: TaskService):
        """
        Initialize the use case.
        
        Args:
            task_service: The task service to use
        """
        self.task_service = task_service
    
    def execute(self, task_id: str) -> bool:
        """
        Execute the use case to delete a task.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False otherwise
        """
        return self.task_service.delete_task(task_id)