"""
Use case for marking a task complete/incomplete.
"""
from typing import Optional
from ...domain.entities.task import Task
from ..services.task_service import TaskService


class CompleteTaskUseCase:
    """Use case for marking a task complete/incomplete."""
    
    def __init__(self, task_service: TaskService):
        """
        Initialize the use case.
        
        Args:
            task_service: The task service to use
        """
        self.task_service = task_service
    
    def execute(self, task_id: str, status: str) -> Optional[Task]:
        """
        Execute the use case to mark a task complete/incomplete.
        
        Args:
            task_id: The ID of the task to update
            status: The desired status ("Complete" or "Incomplete")
            
        Returns:
            The updated task if successful, None otherwise
        """
        if status.lower() == "complete":
            return self.task_service.mark_task_complete(task_id)
        elif status.lower() == "incomplete":
            return self.task_service.mark_task_incomplete(task_id)
        else:
            raise ValueError(f"Invalid status: {status}. Expected 'Complete' or 'Incomplete'")