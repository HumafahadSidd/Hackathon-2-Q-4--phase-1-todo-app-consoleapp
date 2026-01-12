"""
Unit tests for the TaskService.
"""
import pytest
from datetime import date
from src.domain.entities.task import Task, TaskStatus, Priority, RecurrencePattern
from src.infrastructure.adapters.in_memory_task_repository import InMemoryTaskRepository
from src.application.services.task_service import TaskService
from src.application.services.validation_service import ValidationService


class TestTaskService:
    """Test cases for the TaskService."""
    
    def setup_method(self):
        """Set up the test environment."""
        self.repository = InMemoryTaskRepository()
        self.validation_service = ValidationService()
        self.task_service = TaskService(self.repository)
    
    def test_add_task_success(self):
        """Test successfully adding a task."""
        task = self.task_service.add_task(
            description="Test task",
            priority="High",
            tags=["test", "important"],
            due_date="2023-12-31"
        )
        
        assert task is not None
        assert task.id.startswith("TASK-")
        assert task.description == "Test task"
        assert task.status == TaskStatus.INCOMPLETE
        assert task.priority == Priority.HIGH
        assert task.tags == ["test", "important"]
        assert task.due_date == date(2023, 12, 31)
        assert task.created_date == date.today()
        assert task.completed_date is None
        assert task.recurrence_pattern == RecurrencePattern.NONE
    
    def test_add_task_with_invalid_description(self):
        """Test adding a task with an invalid description."""
        task = self.task_service.add_task(
            description="",  # Invalid: empty
            priority="High"
        )
        
        assert task is None
    
    def test_add_task_with_invalid_priority(self):
        """Test adding a task with an invalid priority."""
        task = self.task_service.add_task(
            description="Test task",
            priority="InvalidPriority"  # Invalid priority
        )
        
        assert task is None
    
    def test_add_task_with_invalid_due_date(self):
        """Test adding a task with an invalid due date."""
        task = self.task_service.add_task(
            description="Test task",
            priority="High",
            due_date="invalid-date"  # Invalid date format
        )
        
        assert task is None
    
    def test_get_task_success(self):
        """Test successfully getting a task."""
        # Add a task first
        added_task = self.task_service.add_task(
            description="Test task",
            priority="Medium"
        )
        
        # Get the task
        retrieved_task = self.task_service.get_task(added_task.id)
        
        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.description == "Test task"
        assert retrieved_task.priority == Priority.MEDIUM
    
    def test_get_task_not_found(self):
        """Test getting a task that doesn't exist."""
        retrieved_task = self.task_service.get_task("TASK-999")
        
        assert retrieved_task is None
    
    def test_get_task_invalid_id(self):
        """Test getting a task with an invalid ID."""
        retrieved_task = self.task_service.get_task("INVALID-ID")
        
        assert retrieved_task is None
    
    def test_update_task_success(self):
        """Test successfully updating a task."""
        # Add a task first
        original_task = self.task_service.add_task(
            description="Original task",
            priority="Low",
            tags=["original"]
        )
        
        # Update the task
        updated_task = self.task_service.update_task(
            task_id=original_task.id,
            description="Updated task",
            priority="High",
            tags=["updated", "new"]
        )
        
        assert updated_task is not None
        assert updated_task.id == original_task.id
        assert updated_task.description == "Updated task"
        assert updated_task.priority == Priority.HIGH
        assert updated_task.tags == ["updated", "new"]
    
    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        updated_task = self.task_service.update_task(
            task_id="TASK-999",
            description="Updated task"
        )
        
        assert updated_task is None
    
    def test_delete_task_success(self):
        """Test successfully deleting a task."""
        # Add a task first
        task_to_delete = self.task_service.add_task(
            description="Task to delete",
            priority="Medium"
        )
        
        # Verify it exists
        assert self.task_service.get_task(task_to_delete.id) is not None
        
        # Delete the task
        result = self.task_service.delete_task(task_to_delete.id)
        
        assert result is True
        assert self.task_service.get_task(task_to_delete.id) is None
    
    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist."""
        result = self.task_service.delete_task("TASK-999")
        
        assert result is False
    
    def test_get_all_tasks(self):
        """Test getting all tasks."""
        # Add multiple tasks
        task1 = self.task_service.add_task(description="Task 1", priority="High")
        task2 = self.task_service.add_task(description="Task 2", priority="Low")
        task3 = self.task_service.add_task(description="Task 3", priority="Medium")
        
        # Get all tasks
        all_tasks = self.task_service.get_all_tasks()
        
        assert len(all_tasks) == 3
        task_ids = {task.id for task in all_tasks}
        assert task1.id in task_ids
        assert task2.id in task_ids
        assert task3.id in task_ids
    
    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        # Add a task
        task = self.task_service.add_task(
            description="Task to complete",
            priority="Medium"
        )
        
        # Verify it's incomplete
        assert task.status == TaskStatus.INCOMPLETE
        assert task.completed_date is None
        
        # Mark as complete
        completed_task = self.task_service.mark_task_complete(task.id)
        
        # Verify it's complete
        assert completed_task.status == TaskStatus.COMPLETE
        assert completed_task.completed_date == date.today()
    
    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        # Add a task and mark it complete
        task = self.task_service.add_task(
            description="Task to mark incomplete",
            priority="Medium"
        )
        completed_task = self.task_service.mark_task_complete(task.id)
        
        # Verify it's complete
        assert completed_task.status == TaskStatus.COMPLETE
        assert completed_task.completed_date == date.today()
        
        # Mark as incomplete
        incomplete_task = self.task_service.mark_task_incomplete(completed_task.id)
        
        # Verify it's incomplete
        assert incomplete_task.status == TaskStatus.INCOMPLETE
        assert incomplete_task.completed_date is None
    
    def test_search_tasks(self):
        """Test searching for tasks."""
        # Add multiple tasks
        task1 = self.task_service.add_task(description="Buy groceries", priority="High")
        task2 = self.task_service.add_task(description="Call dentist", priority="Medium")
        task3 = self.task_service.add_task(description="Finish report", priority="High")
        
        # Search for tasks containing "groceries"
        results = self.task_service.search_tasks("groceries")
        
        assert len(results) == 1
        assert results[0].id == task1.id
        assert "groceries" in results[0].description.lower()
    
    def test_search_tasks_no_results(self):
        """Test searching for tasks with no matches."""
        # Add a task
        self.task_service.add_task(description="Buy groceries", priority="High")
        
        # Search for tasks containing "nonexistent"
        results = self.task_service.search_tasks("nonexistent")
        
        assert len(results) == 0
    
    def test_filter_tasks_by_status(self):
        """Test filtering tasks by status."""
        # Add tasks with different statuses
        task1 = self.task_service.add_task(description="Task 1", priority="High")
        task2 = self.task_service.add_task(description="Task 2", priority="Low")
        task3 = self.task_service.add_task(description="Task 3", priority="Medium")
        
        # Mark one task as complete
        self.task_service.mark_task_complete(task2.id)
        
        # Filter by complete status
        complete_tasks = self.task_service.filter_tasks(status="Complete")
        
        assert len(complete_tasks) == 1
        assert complete_tasks[0].status == TaskStatus.COMPLETE
        
        # Filter by incomplete status
        incomplete_tasks = self.task_service.filter_tasks(status="Incomplete")
        
        assert len(incomplete_tasks) == 2
        for task in incomplete_tasks:
            assert task.status == TaskStatus.INCOMPLETE
    
    def test_filter_tasks_by_priority(self):
        """Test filtering tasks by priority."""
        # Add tasks with different priorities
        task1 = self.task_service.add_task(description="High priority", priority="High")
        task2 = self.task_service.add_task(description="Low priority", priority="Low")
        task3 = self.task_service.add_task(description="Medium priority", priority="Medium")
        
        # Filter by high priority
        high_priority_tasks = self.task_service.filter_tasks(priority="High")
        
        assert len(high_priority_tasks) == 1
        assert high_priority_tasks[0].priority == Priority.HIGH
        assert "High priority" in high_priority_tasks[0].description
    
    def test_sort_tasks_by_priority(self):
        """Test sorting tasks by priority."""
        # Add tasks with different priorities
        task1 = self.task_service.add_task(description="Low priority", priority="Low")
        task2 = self.task_service.add_task(description="High priority", priority="High")
        task3 = self.task_service.add_task(description="Medium priority", priority="Medium")
        
        # Sort by priority (default ascending: High, Medium, Low)
        sorted_tasks = self.task_service.sort_tasks(by="priority")
        
        # In ascending order, High should come first (value 1), then Medium (2), then Low (3)
        assert len(sorted_tasks) == 3
        assert sorted_tasks[0].priority == Priority.HIGH
        assert sorted_tasks[1].priority == Priority.MEDIUM
        assert sorted_tasks[2].priority == Priority.LOW