"""
Validation service for user inputs.
"""
from datetime import datetime, date
import re
from typing import List, Optional
from ...domain.entities.task import Task, Priority, RecurrencePattern


class ValidationService:
    """Service for validating user inputs according to defined rules."""
    
    @staticmethod
    def validate_task_description(description: str) -> bool:
        """
        Validate task description.
        
        Args:
            description: The task description to validate
            
        Returns:
            True if valid, False otherwise
        """
        # VR-001: Description must be between 1 and 500 characters
        if not (1 <= len(description) <= 500):
            return False
        
        # VR-002: Description cannot be empty or contain only whitespace
        if not description or not description.strip():
            return False
        
        # VR-003: Description cannot contain control characters
        if any(ord(c) < 32 for c in description):
            return False
        
        return True
    
    @staticmethod
    def validate_task_id(task_id: str) -> bool:
        """
        Validate task ID.
        
        Args:
            task_id: The task ID to validate
            
        Returns:
            True if valid, False otherwise
        """
        # VR-004: Task ID must exist in the current task list
        # This check is performed against the repository, not in validation service alone
        # VR-005: Task ID must be a valid identifier format
        # For our system, valid format is TASK-{number}
        return bool(re.match(r'^TASK-\d+$', task_id))
    
    @staticmethod
    def validate_priority(priority: str) -> bool:
        """
        Validate priority value.
        
        Args:
            priority: The priority value to validate
            
        Returns:
            True if valid, False otherwise
        """
        # VR-006: Priority value must be exactly "High", "Medium", or "Low" (case-insensitive)
        priority_upper = priority.upper()
        valid_priorities = {"HIGH", "MEDIUM", "LOW"}
        return priority_upper in valid_priorities
    
    @staticmethod
    def normalize_priority(priority: str) -> Priority:
        """
        Normalize priority string to Priority enum.
        
        Args:
            priority: The priority string to normalize
            
        Returns:
            The corresponding Priority enum value
        """
        priority_upper = priority.upper()
        if priority_upper == "HIGH":
            return Priority.HIGH
        elif priority_upper == "MEDIUM":
            return Priority.MEDIUM
        elif priority_upper == "LOW":
            return Priority.LOW
        else:
            raise ValueError(f"Invalid priority: {priority}")
    
    @staticmethod
    def validate_tag(tag: str) -> bool:
        """
        Validate a single tag.
        
        Args:
            tag: The tag to validate
            
        Returns:
            True if valid, False otherwise
        """
        # VR-008: Each tag must be between 1 and 50 characters
        if not (1 <= len(tag) <= 50):
            return False
        
        # VR-009: Tags cannot contain special characters except hyphens and underscores
        if not re.match(r'^[a-zA-Z0-9_-]+$', tag):
            return False
        
        return True
    
    @staticmethod
    def validate_tags(tags: List[str]) -> bool:
        """
        Validate a list of tags.
        
        Args:
            tags: The list of tags to validate
            
        Returns:
            True if valid, False otherwise
        """
        # Validate each individual tag
        for tag in tags:
            if not ValidationService.validate_tag(tag):
                return False
        
        # VR-010: Duplicate tags on a single task are not allowed
        if len(tags) != len(set(tags)):
            return False
        
        # Max 5 tags per task (as specified in clarifications)
        if len(tags) > 5:
            return False
        
        return True
    
    @staticmethod
    def validate_date(date_str: str) -> bool:
        """
        Validate date string in YYYY-MM-DD format.
        
        Args:
            date_str: The date string to validate
            
        Returns:
            True if valid, False otherwise
        """
        # VR-011: Date must be in YYYY-MM-DD format
        try:
            parsed_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            return False
        
        # VR-012: Date must be a valid calendar date (already checked by strptime)
        # VR-013: Due date for non-recurring tasks must be today or in the future
        # This check depends on context, so we just validate format here
        
        return True
    
    @staticmethod
    def parse_date(date_str: str) -> date:
        """
        Parse date string to date object.
        
        Args:
            date_str: The date string to parse
            
        Returns:
            The parsed date object
        """
        return datetime.strptime(date_str, '%Y-%m-%d').date()
    
    @staticmethod
    def validate_recurrence_pattern(pattern: str) -> bool:
        """
        Validate recurrence pattern.
        
        Args:
            pattern: The recurrence pattern to validate
            
        Returns:
            True if valid, False otherwise
        """
        # VR-014: Recurrence pattern must be exactly "None", "Daily", "Weekly", or "Monthly" (case-insensitive)
        pattern_upper = pattern.upper()
        valid_patterns = {"NONE", "DAILY", "WEEKLY", "MONTHLY"}
        return pattern_upper in valid_patterns
    
    @staticmethod
    def normalize_recurrence_pattern(pattern: str) -> RecurrencePattern:
        """
        Normalize recurrence pattern string to RecurrencePattern enum.
        
        Args:
            pattern: The recurrence pattern string to normalize
            
        Returns:
            The corresponding RecurrencePattern enum value
        """
        pattern_upper = pattern.upper()
        if pattern_upper == "NONE":
            return RecurrencePattern.NONE
        elif pattern_upper == "DAILY":
            return RecurrencePattern.DAILY
        elif pattern_upper == "WEEKLY":
            return RecurrencePattern.WEEKLY
        elif pattern_upper == "MONTHLY":
            return RecurrencePattern.MONTHLY
        else:
            raise ValueError(f"Invalid recurrence pattern: {pattern}")
    
    @staticmethod
    def validate_search_query(query: str) -> bool:
        """
        Validate search query.
        
        Args:
            query: The search query to validate
            
        Returns:
            True if valid, False otherwise
        """
        # VR-016: Search query must be between 1 and 100 characters
        if not (1 <= len(query) <= 100):
            return False
        
        # VR-017: Search query cannot contain control characters
        if any(ord(c) < 32 for c in query):
            return False
        
        return True