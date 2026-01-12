"""
Use case for searching tasks.
"""
from typing import List
from ...domain.entities.task import Task
from ..services.task_service import TaskService


class SearchTasksUseCase:
    """Use case for searching tasks."""
    
    def __init__(self, task_service: TaskService):
        """
        Initialize the use case.
        
        Args:
            task_service: The task service to use
        """
        self.task_service = task_service
    
    def execute(self, keyword: str) -> List[Task]:
        """
        Execute the use case to search tasks by keyword.
        
        Args:
            keyword: The keyword to search for
            
        Returns:
            A list of tasks containing the keyword in their description
        """
        return self.task_service.search_tasks(keyword)