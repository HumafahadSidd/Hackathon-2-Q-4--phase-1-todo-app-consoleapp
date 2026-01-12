"""
Use case for filtering tasks.
"""
from typing import List, Optional
from ...domain.entities.task import Task
from ..services.task_service import TaskService


class FilterTasksUseCase:
    """Use case for filtering tasks."""
    
    def __init__(self, task_service: TaskService):
        """
        Initialize the use case.
        
        Args:
            task_service: The task service to use
        """
        self.task_service = task_service
    
    def execute(self, 
                status: Optional[str] = None,
                priority: Optional[str] = None,
                tags: Optional[List[str]] = None) -> List[Task]:
        """
        Execute the use case to filter tasks.
        
        Args:
            status: Filter by task status
            priority: Filter by task priority
            tags: Filter by tags (task must have at least one of these tags)
            
        Returns:
            A list of tasks matching the filter criteria
        """
        return self.task_service.filter_tasks(status, priority, tags)