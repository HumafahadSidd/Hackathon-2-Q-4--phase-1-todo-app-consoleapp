"""
Task service for business logic operations.
"""
from datetime import date
from typing import List, Optional
from ...domain.entities.task import Task, TaskStatus, Priority, RecurrencePattern
from ...domain.repositories.task_repository import TaskRepository
from .validation_service import ValidationService


class TaskService:
    """Service for handling task business logic."""
    
    def __init__(self, task_repository: TaskRepository):
        """
        Initialize the task service.
        
        Args:
            task_repository: The repository for task storage operations
        """
        self.task_repository = task_repository
        self.validation_service = ValidationService()
    
    def add_task(self, 
                description: str,
                priority: Optional[str] = None,
                tags: Optional[List[str]] = None,
                due_date: Optional[str] = None,
                recurrence_pattern: Optional[str] = None) -> Optional[Task]:
        """
        Add a new task.
        
        Args:
            description: The task description
            priority: The task priority (High, Medium, Low)
            tags: List of tags for the task
            due_date: Due date in YYYY-MM-DD format
            recurrence_pattern: Recurrence pattern (None, Daily, Weekly, Monthly)
            
        Returns:
            The created task if successful, None otherwise
        """
        # Validate inputs
        if not self.validation_service.validate_task_description(description):
            return None
        
        # Normalize and validate priority if provided
        priority_enum = None
        if priority:
            if not self.validation_service.validate_priority(priority):
                return None
            priority_enum = self.validation_service.normalize_priority(priority)
        else:
            priority_enum = Priority.MEDIUM  # Default priority
        
        # Validate tags if provided
        if tags:
            if not self.validation_service.validate_tags(tags):
                return None
        else:
            tags = []
        
        # Validate due date if provided
        due_date_obj = None
        if due_date:
            if not self.validation_service.validate_date(due_date):
                return None
            due_date_obj = self.validation_service.parse_date(due_date)
        
        # Validate recurrence pattern if provided
        recurrence_enum = RecurrencePattern.NONE
        if recurrence_pattern:
            if not self.validation_service.validate_recurrence_pattern(recurrence_pattern):
                return None
            recurrence_enum = self.validation_service.normalize_recurrence_pattern(recurrence_pattern)
        
        # Create the task
        task = Task(
            id="",  # Will be assigned by repository
            description=description,
            status=TaskStatus.INCOMPLETE,
            priority=priority_enum,
            tags=tags,
            due_date=due_date_obj,
            recurrence_pattern=recurrence_enum
        )
        
        # Set next occurrence for recurring tasks
        if recurrence_enum != RecurrencePattern.NONE and due_date_obj:
            task.next_occurrence = due_date_obj
        
        return self.task_repository.add_task(task)
    
    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Get a task by ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The task if found, None otherwise
        """
        if not self.validation_service.validate_task_id(task_id):
            return None
        return self.task_repository.get_task(task_id)
    
    def update_task(self, 
                   task_id: str,
                   description: Optional[str] = None,
                   priority: Optional[str] = None,
                   tags: Optional[List[str]] = None,
                   due_date: Optional[str] = None,
                   recurrence_pattern: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task.
        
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
        # Validate task ID
        if not self.validation_service.validate_task_id(task_id):
            return None
        
        # Get the existing task
        existing_task = self.task_repository.get_task(task_id)
        if not existing_task:
            return None
        
        # Use existing values if not provided
        new_description = description if description is not None else existing_task.description
        new_priority = existing_task.priority
        if priority:
            if not self.validation_service.validate_priority(priority):
                return None
            new_priority = self.validation_service.normalize_priority(priority)
        else:
            new_priority = existing_task.priority
        
        new_tags = existing_task.tags
        if tags:
            if not self.validation_service.validate_tags(tags):
                return None
            new_tags = tags
        else:
            new_tags = existing_task.tags
        
        new_due_date = existing_task.due_date
        if due_date:
            if not self.validation_service.validate_date(due_date):
                return None
            new_due_date = self.validation_service.parse_date(due_date)
        
        new_recurrence = existing_task.recurrence_pattern
        if recurrence_pattern:
            if not self.validation_service.validate_recurrence_pattern(recurrence_pattern):
                return None
            new_recurrence = self.validation_service.normalize_recurrence_pattern(recurrence_pattern)
        
        # Validate the new description if it's being updated
        if description != existing_task.description:
            if not self.validation_service.validate_task_description(new_description):
                return None
        
        # Create updated task
        updated_task = Task(
            id=existing_task.id,
            description=new_description,
            status=existing_task.status,
            priority=new_priority,
            tags=new_tags,
            due_date=new_due_date,
            created_date=existing_task.created_date,
            completed_date=existing_task.completed_date,
            recurrence_pattern=new_recurrence,
            next_occurrence=existing_task.next_occurrence
        )
        
        # Update next occurrence for recurring tasks
        if new_recurrence != RecurrencePattern.NONE and new_due_date:
            updated_task.next_occurrence = new_due_date
        
        return self.task_repository.update_task(task_id, updated_task)
    
    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False otherwise
        """
        if not self.validation_service.validate_task_id(task_id):
            return False
        return self.task_repository.delete_task(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.
        
        Returns:
            A list of all tasks
        """
        return self.task_repository.get_all_tasks()
    
    def mark_task_complete(self, task_id: str) -> Optional[Task]:
        """
        Mark a task as complete.
        
        Args:
            task_id: The ID of the task to mark complete
            
        Returns:
            The completed task (or new recurring instance) if successful, None otherwise
        """
        if not self.validation_service.validate_task_id(task_id):
            return None
        
        task = self.task_repository.get_task(task_id)
        if not task:
            return None
        
        # Handle recurring tasks
        if task.recurrence_pattern != RecurrencePattern.NONE:
            # Mark current task as complete
            task.status = TaskStatus.COMPLETE
            task.completed_date = date.today()
            
            # Create a new instance for the recurring task
            new_task = Task(
                id="",  # Will be assigned by repository
                description=task.description,
                status=TaskStatus.INCOMPLETE,
                priority=task.priority,
                tags=task.tags,
                due_date=task._calculate_next_due_date(),
                created_date=date.today(),
                completed_date=None,
                recurrence_pattern=task.recurrence_pattern,
                next_occurrence=task._calculate_next_occurrence()
            )
            
            # Add the new recurring instance
            new_task = self.task_repository.add_task(new_task)
            return new_task
        else:
            # For non-recurring tasks, just update the status
            task.status = TaskStatus.COMPLETE
            task.completed_date = date.today()
            return self.task_repository.update_task(task_id, task)
    
    def mark_task_incomplete(self, task_id: str) -> Optional[Task]:
        """
        Mark a task as incomplete.
        
        Args:
            task_id: The ID of the task to mark incomplete
            
        Returns:
            The updated task if successful, None otherwise
        """
        if not self.validation_service.validate_task_id(task_id):
            return None
        
        task = self.task_repository.get_task(task_id)
        if not task:
            return None
        
        # Update task status
        task.status = TaskStatus.INCOMPLETE
        task.completed_date = None
        return self.task_repository.update_task(task_id, task)
    
    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Search tasks by keyword in description.
        
        Args:
            keyword: The keyword to search for
            
        Returns:
            A list of tasks containing the keyword in their description
        """
        if not self.validation_service.validate_search_query(keyword):
            return []
        
        all_tasks = self.get_all_tasks()
        keyword_lower = keyword.lower()
        return [
            task for task in all_tasks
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
        all_tasks = self.get_all_tasks()
        filtered_tasks = all_tasks
        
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
                if any(tag.lower() in [t.lower() for t in task.tags] for tag in tags)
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
        all_tasks = self.get_all_tasks()
        
        if by == "name":
            return sorted(all_tasks, 
                         key=lambda task: task.description.lower(), 
                         reverse=not ascending)
        elif by == "priority":
            # Sort by priority: High, Medium, Low
            priority_order = {"High": 1, "Medium": 2, "Low": 3}
            return sorted(all_tasks, 
                         key=lambda task: priority_order[task.priority.value], 
                         reverse=not ascending)
        elif by == "due_date":
            return sorted(all_tasks, 
                         key=lambda task: task.due_date or date.max, 
                         reverse=not ascending)
        elif by == "status":
            # Sort by status: Incomplete, Complete
            status_order = {"Incomplete": 1, "Complete": 2}
            return sorted(all_tasks, 
                         key=lambda task: status_order[task.status.value], 
                         reverse=not ascending)
        elif by == "created_date":
            return sorted(all_tasks, 
                         key=lambda task: task.created_date, 
                         reverse=not ascending)
        else:
            # Default sort by creation date
            return sorted(all_tasks, 
                         key=lambda task: task.created_date, 
                         reverse=not ascending)