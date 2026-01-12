"""
Unit tests for the Task entity.
"""
import pytest
from datetime import date
from src.domain.entities.task import Task, TaskStatus, Priority, RecurrencePattern


class TestTask:
    """Test cases for the Task entity."""
    
    def test_create_task_with_valid_data(self):
        """Test creating a task with valid data."""
        task = Task(
            id="TASK-1",
            description="Test task",
            status=TaskStatus.INCOMPLETE,
            priority=Priority.MEDIUM,
            tags=["test", "important"],
            due_date=date(2023, 12, 31)
        )
        
        assert task.id == "TASK-1"
        assert task.description == "Test task"
        assert task.status == TaskStatus.INCOMPLETE
        assert task.priority == Priority.MEDIUM
        assert task.tags == ["test", "important"]
        assert task.due_date == date(2023, 12, 31)
        assert task.created_date == date.today()
        assert task.completed_date is None
        assert task.recurrence_pattern == RecurrencePattern.NONE
        assert task.next_occurrence is None
    
    def test_create_task_with_defaults(self):
        """Test creating a task with minimal required data."""
        task = Task(
            id="TASK-2",
            description="Simple task",
            status=TaskStatus.INCOMPLETE,
            priority=Priority.MEDIUM,
            tags=[]
        )
        
        assert task.id == "TASK-2"
        assert task.description == "Simple task"
        assert task.status == TaskStatus.INCOMPLETE
        assert task.priority == Priority.MEDIUM
        assert task.tags == []
        assert task.due_date is None
        assert task.created_date == date.today()
        assert task.completed_date is None
        assert task.recurrence_pattern == RecurrencePattern.NONE
        assert task.next_occurrence is None
    
    def test_task_description_cannot_be_empty(self):
        """Test that a task cannot be created with an empty description."""
        with pytest.raises(ValueError, match="Task description cannot be empty or contain only whitespace"):
            Task(
                id="TASK-3",
                description="",
                status=TaskStatus.INCOMPLETE,
                priority=Priority.MEDIUM,
                tags=[]
            )
    
    def test_task_description_cannot_contain_only_whitespace(self):
        """Test that a task cannot be created with a description containing only whitespace."""
        with pytest.raises(ValueError, match="Task description cannot be empty or contain only whitespace"):
            Task(
                id="TASK-4",
                description="   ",
                status=TaskStatus.INCOMPLETE,
                priority=Priority.MEDIUM,
                tags=[]
            )
    
    def test_task_due_date_must_be_future_for_non_recurring(self):
        """Test that non-recurring tasks cannot have past due dates."""
        past_date = date(2020, 1, 1)  # A date in the past
        
        with pytest.raises(ValueError, match="Due date for non-recurring tasks must be today or in the future"):
            Task(
                id="TASK-5",
                description="Past due task",
                status=TaskStatus.INCOMPLETE,
                priority=Priority.MEDIUM,
                tags=[],
                due_date=past_date
            )
    
    def test_task_cannot_have_completed_date_if_incomplete(self):
        """Test that incomplete tasks cannot have a completed date."""
        with pytest.raises(ValueError, match="Incomplete tasks cannot have a completed date"):
            Task(
                id="TASK-6",
                description="Incomplete task",
                status=TaskStatus.INCOMPLETE,
                priority=Priority.MEDIUM,
                tags=[],
                completed_date=date.today()
            )
    
    def test_non_recurring_task_cannot_have_next_occurrence(self):
        """Test that non-recurring tasks cannot have a next occurrence date."""
        with pytest.raises(ValueError, match="Non-recurring tasks cannot have a next occurrence date"):
            Task(
                id="TASK-7",
                description="Non-recurring task",
                status=TaskStatus.INCOMPLETE,
                priority=Priority.MEDIUM,
                tags=[],
                next_occurrence=date.today()
            )
    
    def test_mark_task_complete_changes_status(self):
        """Test that marking a task complete changes its status."""
        task = Task(
            id="TASK-8",
            description="Task to complete",
            status=TaskStatus.INCOMPLETE,
            priority=Priority.MEDIUM,
            tags=[]
        )
        
        # Initially incomplete
        assert task.status == TaskStatus.INCOMPLETE
        assert task.completed_date is None
        
        # Mark as complete
        task.mark_complete()
        
        # Now complete
        assert task.status == TaskStatus.COMPLETE
        assert task.completed_date == date.today()
    
    def test_mark_task_complete_already_complete(self):
        """Test that marking an already complete task returns the same task."""
        task = Task(
            id="TASK-9",
            description="Already complete task",
            status=TaskStatus.COMPLETE,
            priority=Priority.MEDIUM,
            tags=[],
            completed_date=date.today()
        )
        
        original_task = task
        returned_task = task.mark_complete()
        
        # Should return the same task instance
        assert returned_task is original_task
        assert returned_task.status == TaskStatus.COMPLETE
    
    def test_mark_task_incomplete_changes_status(self):
        """Test that marking a task incomplete changes its status."""
        task = Task(
            id="TASK-10",
            description="Task to mark incomplete",
            status=TaskStatus.COMPLETE,
            priority=Priority.MEDIUM,
            tags=[],
            completed_date=date.today()
        )
        
        # Initially complete
        assert task.status == TaskStatus.COMPLETE
        assert task.completed_date is not None
        
        # Mark as incomplete
        task.mark_incomplete()
        
        # Now incomplete
        assert task.status == TaskStatus.INCOMPLETE
        assert task.completed_date is None