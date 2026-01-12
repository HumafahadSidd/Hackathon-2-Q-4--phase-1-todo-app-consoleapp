"""
TaskList entity representing a collection of tasks.
"""
from datetime import date
from typing import List, Optional
from .task import Task


class TaskList:
    """
    Represents a collection of tasks with operations for adding, removing, 
    searching, filtering, and sorting.
    """
    
    def __init__(self):
        """Initialize an empty task list."""
        self.tasks: List[Task] = []
        self.next_id = 1
    
    def add_task(self, task: Task) -> Task:
        """
        Add a task to the list.
        
        Args:
            task: The task to add
            
        Returns:
            The added task with assigned ID if not already set
        """
        if not task.id or task.id.startswith("TASK-0"):
            task.id = f"TASK-{self.next_id}"
            self.next_id += 1
        self.tasks.append(task)
        return task
    
    def remove_task(self, task_id: str) -> bool:
        """
        Remove a task from the list by ID.
        
        Args:
            task_id: The ID of the task to remove
            
        Returns:
            True if the task was found and removed, False otherwise
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False
    
    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Get a task by ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the list.
        
        Returns:
            A list of all tasks
        """
        return self.tasks.copy()
    
    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Search tasks by keyword in description.
        
        Args:
            keyword: The keyword to search for
            
        Returns:
            A list of tasks containing the keyword in their description
        """
        keyword_lower = keyword.lower()
        return [
            task for task in self.tasks
            if keyword_lower in task.description.lower()
        ]
    
    def filter_tasks(self, 
                    status: Optional[str] = None,
                    priority: Optional[str] = None,
                    tags: Optional[List[str]] = None) -> List[Task]:
        """
        Filter tasks by various criteria.
        
        Args:
            status: Filter by task status
            priority: Filter by task priority
            tags: Filter by tags (task must have at least one of these tags)
            
        Returns:
            A list of tasks matching the filter criteria
        """
        filtered_tasks = self.tasks
        
        if status:
            status_lower = status.lower()
            filtered_tasks = [
                task for task in filtered_tasks
                if task.status.value.lower() == status_lower
            ]
        
        if priority:
            priority_lower = priority.lower()
            filtered_tasks = [
                task for task in filtered_tasks
                if task.priority.value.lower() == priority_lower
            ]
        
        if tags:
            filtered_tasks = [
                task for task in filtered_tasks
                if any(tag in task.tags for tag in tags)
            ]
        
        return filtered_tasks
    
    def sort_tasks(self, 
                  by: str = "created_date", 
                  ascending: bool = True) -> List[Task]:
        """
        Sort tasks by a specified attribute.
        
        Args:
            by: The attribute to sort by ('name', 'priority', 'due_date', 'status', 'created_date')
            ascending: Whether to sort in ascending order (default True)
            
        Returns:
            A sorted list of tasks
        """
        if by == "name":
            return sorted(self.tasks, 
                         key=lambda task: task.description.lower(), 
                         reverse=not ascending)
        elif by == "priority":
            # Sort by priority: High, Medium, Low
            priority_order = {"High": 1, "Medium": 2, "Low": 3}
            return sorted(self.tasks, 
                         key=lambda task: priority_order[task.priority.value], 
                         reverse=not ascending)
        elif by == "due_date":
            return sorted(self.tasks, 
                         key=lambda task: task.due_date or date.max, 
                         reverse=not ascending)
        elif by == "status":
            # Sort by status: Incomplete, Complete
            status_order = {"Incomplete": 1, "Complete": 2}
            return sorted(self.tasks, 
                         key=lambda task: status_order[task.status.value], 
                         reverse=not ascending)
        elif by == "created_date":
            return sorted(self.tasks, 
                         key=lambda task: task.created_date, 
                         reverse=not ascending)
        else:
            # Default sort by creation date
            return sorted(self.tasks, 
                         key=lambda task: task.created_date, 
                         reverse=not ascending)