"""
Task entity representing a single item in the todo list.
"""
from datetime import date, datetime, timedelta
from enum import Enum
from typing import List, Optional
from dataclasses import dataclass


class TaskStatus(Enum):
    """Enumeration for task status."""
    COMPLETE = "Complete"
    INCOMPLETE = "Incomplete"


class Priority(Enum):
    """Enumeration for task priority."""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class RecurrencePattern(Enum):
    """Enumeration for task recurrence patterns."""
    NONE = "None"
    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"


@dataclass
class Task:
    """
    Represents a single task in the todo list.
    
    Attributes:
        id: Unique identifier for the task
        description: The text description of the task
        status: The completion status of the task
        priority: The priority level of the task
        tags: User-defined categories for the task
        due_date: The date by which the task should be completed
        created_date: The date the task was created
        completed_date: The date the task was marked complete
        recurrence_pattern: The recurrence pattern for recurring tasks
        next_occurrence: The date of the next occurrence for recurring tasks
    """
    
    id: str
    description: str
    status: TaskStatus
    priority: Priority
    tags: List[str]
    due_date: Optional[date] = None
    created_date: date = None
    completed_date: Optional[date] = None
    recurrence_pattern: RecurrencePattern = RecurrencePattern.NONE
    next_occurrence: Optional[date] = None
    
    def __post_init__(self):
        """Initialize dates if not provided."""
        if self.created_date is None:
            self.created_date = date.today()
        
        # Validate business rules
        self._validate()
    
    def _validate(self):
        """Validate business rules for the task."""
        # Rule: A task's description cannot be empty or contain only whitespace
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty or contain only whitespace")
        
        # Rule: A task's due date must be a valid date in the future (for non-recurring tasks)
        if (self.due_date and 
            self.recurrence_pattern == RecurrencePattern.NONE and 
            self.due_date < date.today()):
            raise ValueError("Due date for non-recurring tasks must be today or in the future")
        
        # Rule: A task cannot have a completed date if its status is "Incomplete"
        if self.status == TaskStatus.INCOMPLETE and self.completed_date is not None:
            raise ValueError("Incomplete tasks cannot have a completed date")
        
        # Rule: A recurring task with pattern "None" cannot have a next_occurrence value
        if (self.recurrence_pattern == RecurrencePattern.NONE and 
            self.next_occurrence is not None):
            raise ValueError("Non-recurring tasks cannot have a next occurrence date")
    
    def mark_complete(self) -> 'Task':
        """
        Mark the task as complete and return a new task instance.
        
        For recurring tasks, this creates a new instance with the same properties
        but a new ID and creation date, and calculates the next occurrence.
        
        Returns:
            A new Task instance marked as complete (or a new recurring instance if applicable)
        """
        if self.status == TaskStatus.COMPLETE:
            return self  # Already complete, return as is
        
        # If it's a recurring task, create a new instance
        if self.recurrence_pattern != RecurrencePattern.NONE:
            new_task = Task(
                id=self._generate_new_id(),  # This would need to be implemented in a service
                description=self.description,
                status=TaskStatus.INCOMPLETE,
                priority=self.priority,
                tags=self.tags.copy(),
                due_date=self._calculate_next_due_date(),
                created_date=date.today(),
                completed_date=None,
                recurrence_pattern=self.recurrence_pattern,
                next_occurrence=self._calculate_next_occurrence()
            )
            # Update the current task to be complete
            self.status = TaskStatus.COMPLETE
            self.completed_date = date.today()
            return new_task
        else:
            # For non-recurring tasks, just update the status
            self.status = TaskStatus.COMPLETE
            self.completed_date = date.today()
            return self
    
    def mark_incomplete(self) -> 'Task':
        """
        Mark the task as incomplete and return the updated task.
        
        Returns:
            The updated Task instance marked as incomplete
        """
        self.status = TaskStatus.INCOMPLETE
        self.completed_date = None
        return self
    
    def _calculate_next_due_date(self) -> Optional[date]:
        """Calculate the next due date based on recurrence pattern."""
        if not self.due_date:
            return None
        
        if self.recurrence_pattern == RecurrencePattern.DAILY:
            return self.due_date + timedelta(days=1)
        elif self.recurrence_pattern == RecurrencePattern.WEEKLY:
            return self.due_date + timedelta(weeks=1)
        elif self.recurrence_pattern == RecurrencePattern.MONTHLY:
            # Simple implementation - add 30 days
            return self.due_date + timedelta(days=30)
        else:
            return None
    
    def _calculate_next_occurrence(self) -> Optional[date]:
        """Calculate the next occurrence date based on recurrence pattern."""
        if self.recurrence_pattern == RecurrencePattern.DAILY:
            return date.today() + timedelta(days=1)
        elif self.recurrence_pattern == RecurrencePattern.WEEKLY:
            return date.today() + timedelta(weeks=1)
        elif self.recurrence_pattern == RecurrencePattern.MONTHLY:
            # Simple implementation - next month
            from datetime import timedelta
            return date.today() + timedelta(days=30)
        else:
            return None
    
    def _generate_new_id(self) -> str:
        """Generate a new ID for recurring tasks."""
        # This is a placeholder - in a real implementation, this would be handled by a service
        return f"TASK-{datetime.now().strftime('%Y%m%d%H%M%S%f')}"