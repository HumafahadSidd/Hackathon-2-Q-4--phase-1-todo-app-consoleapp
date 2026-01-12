"""
Use case for adding a task.
"""
from typing import List, Optional
from ...domain.entities.task import Task
from ..services.task_service import TaskService


class AddTaskUseCase:
    """Use case for adding a new task."""
    
    def __init__(self, task_service: TaskService):
        """
        Initialize the use case.
        
        Args:
            task_service: The task service to use
        """
        self.task_service = task_service
    
    def execute(self, 
               description: str,
               priority: Optional[str] = None,
               tags: Optional[List[str]] = None,
               due_date: Optional[str] = None,
               recurrence_pattern: Optional[str] = None) -> Optional[Task]:
        """
        Execute the use case to add a task.
        
        Args:
            description: The task description
            priority: The task priority (High, Medium, Low)
            tags: List of tags for the task
            due_date: Due date in YYYY-MM-DD format
            recurrence_pattern: Recurrence pattern (None, Daily, Weekly, Monthly)
            
        Returns:
            The created task if successful, None otherwise
        """
        return self.task_service.add_task(
            description=description,
            priority=priority,
            tags=tags,
            due_date=due_date,
            recurrence_pattern=recurrence_pattern
        )