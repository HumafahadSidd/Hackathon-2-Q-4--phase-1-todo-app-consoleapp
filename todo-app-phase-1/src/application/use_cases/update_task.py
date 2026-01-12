"""
Use case for updating a task.
"""
from typing import List, Optional
from ...domain.entities.task import Task
from ..services.task_service import TaskService


class UpdateTaskUseCase:
    """Use case for updating a task."""
    
    def __init__(self, task_service: TaskService):
        """
        Initialize the use case.
        
        Args:
            task_service: The task service to use
        """
        self.task_service = task_service
    
    def execute(self, 
               task_id: str,
               description: Optional[str] = None,
               priority: Optional[str] = None,
               tags: Optional[List[str]] = None,
               due_date: Optional[str] = None,
               recurrence_pattern: Optional[str] = None) -> Optional[Task]:
        """
        Execute the use case to update a task.
        
        Args:
            task_id: The ID of the task to update
            description: The new task description (optional)
            priority: The new task priority (optional)
            tags: The new list of tags (optional)
            due_date: The new due date (optional)
            recurrence_pattern: The new recurrence pattern (optional)
            
        Returns:
            The updated task if successful, None otherwise
        """
        return self.task_service.update_task(
            task_id=task_id,
            description=description,
            priority=priority,
            tags=tags,
            due_date=due_date,
            recurrence_pattern=recurrence_pattern
        )