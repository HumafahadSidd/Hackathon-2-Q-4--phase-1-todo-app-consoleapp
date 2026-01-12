"""
CLI menu for the todo application.
"""
from typing import List, Optional
from ...application.use_cases.add_task import AddTaskUseCase
from ...application.use_cases.delete_task import DeleteTaskUseCase
from ...application.use_cases.update_task import UpdateTaskUseCase
from ...application.use_cases.list_tasks import ListTasksUseCase
from ...application.use_cases.complete_task import CompleteTaskUseCase
from ...application.use_cases.search_tasks import SearchTasksUseCase
from ...application.use_cases.filter_tasks import FilterTasksUseCase
from ...application.use_cases.sort_tasks import SortTasksUseCase
from ...domain.entities.task import Task


class Menu:
    """Console menu for the todo application."""
    
    def __init__(self,
                 add_task_uc: AddTaskUseCase,
                 delete_task_uc: DeleteTaskUseCase,
                 update_task_uc: UpdateTaskUseCase,
                 list_tasks_uc: ListTasksUseCase,
                 complete_task_uc: CompleteTaskUseCase,
                 search_tasks_uc: SearchTasksUseCase,
                 filter_tasks_uc: FilterTasksUseCase,
                 sort_tasks_uc: SortTasksUseCase):
        """
        Initialize the menu.
        
        Args:
            add_task_uc: Use case for adding tasks
            delete_task_uc: Use case for deleting tasks
            update_task_uc: Use case for updating tasks
            list_tasks_uc: Use case for listing tasks
            complete_task_uc: Use case for completing tasks
            search_tasks_uc: Use case for searching tasks
            filter_tasks_uc: Use case for filtering tasks
            sort_tasks_uc: Use case for sorting tasks
        """
        self.add_task_uc = add_task_uc
        self.delete_task_uc = delete_task_uc
        self.update_task_uc = update_task_uc
        self.list_tasks_uc = list_tasks_uc
        self.complete_task_uc = complete_task_uc
        self.search_tasks_uc = search_tasks_uc
        self.filter_tasks_uc = filter_tasks_uc
        self.sort_tasks_uc = sort_tasks_uc
    
    def display_menu(self):
        """Display the main menu."""
        print("\n" + "="*50)
        print("Welcome to the Todo App!")
        print("="*50)
        print("Main Menu:")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete/Incomplete")
        print("6. Search Tasks")
        print("7. Filter Tasks")
        print("8. Sort Tasks")
        print("9. Exit")
        print("-"*50)
    
    def handle_choice(self, choice: str) -> bool:
        """
        Handle the user's menu choice.
        
        Args:
            choice: The user's menu choice
            
        Returns:
            True if the application should continue, False to exit
        """
        if choice == "1":
            self._handle_add_task()
        elif choice == "2":
            self._handle_list_tasks()
        elif choice == "3":
            self._handle_update_task()
        elif choice == "4":
            self._handle_delete_task()
        elif choice == "5":
            self._handle_complete_task()
        elif choice == "6":
            self._handle_search_tasks()
        elif choice == "7":
            self._handle_filter_tasks()
        elif choice == "8":
            self._handle_sort_tasks()
        elif choice == "9":
            print("Thank you for using the Todo App. Goodbye!")
            return False
        else:
            print("Invalid choice. Please enter a number between 1 and 9.")
        
        return True
    
    def _handle_add_task(self):
        """Handle adding a new task."""
        print("\n--- Add Task ---")
        description = input("Enter task description: ").strip()
        
        if not description:
            print("Task description cannot be empty.")
            return
        
        # Get priority (optional)
        priority_input = input("Enter priority (High/Medium/Low) [optional]: ").strip()
        priority = priority_input if priority_input else None
        
        # Get tags (optional)
        tags_input = input("Enter tags (comma-separated) [optional]: ").strip()
        tags = [tag.strip() for tag in tags_input.split(",")] if tags_input else None
        
        # Get due date (optional)
        due_date_input = input("Enter due date (YYYY-MM-DD) [optional]: ").strip()
        due_date = due_date_input if due_date_input else None
        
        # Get recurrence pattern (optional)
        recurrence_input = input("Enter recurrence pattern (None/Daily/Weekly/Monthly) [optional]: ").strip()
        recurrence = recurrence_input if recurrence_input else None
        
        # Add the task
        task = self.add_task_uc.execute(
            description=description,
            priority=priority,
            tags=tags,
            due_date=due_date,
            recurrence_pattern=recurrence
        )
        
        if task:
            print(f"Task added successfully with ID: {task.id}")
        else:
            print("Failed to add task. Please check your inputs.")
    
    def _handle_list_tasks(self):
        """Handle listing all tasks."""
        print("\n--- All Tasks ---")
        tasks = self.list_tasks_uc.execute()
        
        if not tasks:
            print("No tasks found.")
            return
        
        for task in tasks:
            status_icon = "✓" if task.status.value == "Complete" else "○"
            priority_str = task.priority.value
            tags_str = ", ".join(task.tags) if task.tags else "None"
            due_str = task.due_date.strftime("%Y-%m-%d") if task.due_date else "None"
            
            print(f"{status_icon} ID: {task.id} | "
                  f"Description: {task.description} | "
                  f"Status: {task.status.value} | "
                  f"Priority: {priority_str} | "
                  f"Tags: {tags_str} | "
                  f"Due: {due_str}")
        
        print(f"\nTotal tasks: {len(tasks)}")
    
    def _handle_update_task(self):
        """Handle updating a task."""
        print("\n--- Update Task ---")
        task_id = input("Enter task ID to update: ").strip()
        
        if not task_id:
            print("Task ID cannot be empty.")
            return
        
        # Get updated fields (optional)
        description_input = input("Enter new description [optional]: ").strip()
        description = description_input if description_input else None
        
        priority_input = input("Enter new priority (High/Medium/Low) [optional]: ").strip()
        priority = priority_input if priority_input else None
        
        tags_input = input("Enter new tags (comma-separated) [optional]: ").strip()
        tags = [tag.strip() for tag in tags_input.split(",")] if tags_input else None
        
        due_date_input = input("Enter new due date (YYYY-MM-DD) [optional]: ").strip()
        due_date = due_date_input if due_date_input else None
        
        recurrence_input = input("Enter new recurrence pattern (None/Daily/Weekly/Monthly) [optional]: ").strip()
        recurrence = recurrence_input if recurrence_input else None
        
        # Update the task
        updated_task = self.update_task_uc.execute(
            task_id=task_id,
            description=description,
            priority=priority,
            tags=tags,
            due_date=due_date,
            recurrence_pattern=recurrence
        )
        
        if updated_task:
            print(f"Task updated successfully.")
        else:
            print("Failed to update task. Please check the task ID and inputs.")
    
    def _handle_delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        task_id = input("Enter task ID to delete: ").strip()
        
        if not task_id:
            print("Task ID cannot be empty.")
            return
        
        success = self.delete_task_uc.execute(task_id)
        
        if success:
            print("Task deleted successfully.")
        else:
            print("Failed to delete task. Please check the task ID.")
    
    def _handle_complete_task(self):
        """Handle marking a task as complete/incomplete."""
        print("\n--- Mark Complete/Incomplete ---")
        task_id = input("Enter task ID: ").strip()
        
        if not task_id:
            print("Task ID cannot be empty.")
            return
        
        status_input = input("Enter new status (Complete/Incomplete): ").strip()
        
        if not status_input:
            print("Status cannot be empty.")
            return
        
        try:
            updated_task = self.complete_task_uc.execute(task_id, status_input)
            
            if updated_task:
                print(f"Task status updated successfully.")
                
                # If it was a recurring task, inform the user about the new instance
                if updated_task.id != task_id:
                    print(f"New recurring instance created with ID: {updated_task.id}")
            else:
                print("Failed to update task status. Please check the task ID and status.")
        except ValueError as e:
            print(f"Error: {e}")
    
    def _handle_search_tasks(self):
        """Handle searching for tasks."""
        print("\n--- Search Tasks ---")
        keyword = input("Enter search keyword: ").strip()
        
        if not keyword:
            print("Search keyword cannot be empty.")
            return
        
        tasks = self.search_tasks_uc.execute(keyword)
        
        if not tasks:
            print("No tasks found matching the keyword.")
            return
        
        print(f"\nFound {len(tasks)} task(s) matching '{keyword}':")
        for task in tasks:
            status_icon = "✓" if task.status.value == "Complete" else "○"
            priority_str = task.priority.value
            tags_str = ", ".join(task.tags) if task.tags else "None"
            due_str = task.due_date.strftime("%Y-%m-%d") if task.due_date else "None"
            
            print(f"{status_icon} ID: {task.id} | "
                  f"Description: {task.description} | "
                  f"Status: {task.status.value} | "
                  f"Priority: {priority_str} | "
                  f"Tags: {tags_str} | "
                  f"Due: {due_str}")
    
    def _handle_filter_tasks(self):
        """Handle filtering tasks."""
        print("\n--- Filter Tasks ---")
        print("Filter by:")
        print("1. Status")
        print("2. Priority")
        print("3. Tags")
        
        filter_choice = input("Enter your choice (1-3): ").strip()
        
        status = None
        priority = None
        tags = None
        
        if filter_choice == "1":
            status_input = input("Enter status (Complete/Incomplete): ").strip()
            if status_input:
                status = status_input
        elif filter_choice == "2":
            priority_input = input("Enter priority (High/Medium/Low): ").strip()
            if priority_input:
                priority = priority_input
        elif filter_choice == "3":
            tags_input = input("Enter tags (comma-separated): ").strip()
            if tags_input:
                tags = [tag.strip() for tag in tags_input.split(",")]
        else:
            print("Invalid choice.")
            return
        
        tasks = self.filter_tasks_uc.execute(status, priority, tags)
        
        if not tasks:
            print("No tasks found matching the filter criteria.")
            return
        
        print(f"\nFound {len(tasks)} task(s) matching the filter:")
        for task in tasks:
            status_icon = "✓" if task.status.value == "Complete" else "○"
            priority_str = task.priority.value
            tags_str = ", ".join(task.tags) if task.tags else "None"
            due_str = task.due_date.strftime("%Y-%m-%d") if task.due_date else "None"
            
            print(f"{status_icon} ID: {task.id} | "
                  f"Description: {task.description} | "
                  f"Status: {task.status.value} | "
                  f"Priority: {priority_str} | "
                  f"Tags: {tags_str} | "
                  f"Due: {due_str}")
    
    def _handle_sort_tasks(self):
        """Handle sorting tasks."""
        print("\n--- Sort Tasks ---")
        print("Sort by:")
        print("1. Name")
        print("2. Priority")
        print("3. Due Date")
        print("4. Status")
        print("5. Created Date")
        
        sort_choice_map = {
            "1": "name",
            "2": "priority", 
            "3": "due_date",
            "4": "status",
            "5": "created_date"
        }
        
        sort_choice = input("Enter your choice (1-5): ").strip()
        sort_by = sort_choice_map.get(sort_choice)
        
        if not sort_by:
            print("Invalid choice.")
            return
        
        order_choice = input("Order (A)scending or (D)escending? [A]: ").strip().upper()
        ascending = order_choice != "D"
        
        tasks = self.sort_tasks_uc.execute(sort_by, ascending)
        
        if not tasks:
            print("No tasks to display.")
            return
        
        print(f"\nTasks sorted by {sort_by} ({'Ascending' if ascending else 'Descending'}):")
        for task in tasks:
            status_icon = "✓" if task.status.value == "Complete" else "○"
            priority_str = task.priority.value
            tags_str = ", ".join(task.tags) if task.tags else "None"
            due_str = task.due_date.strftime("%Y-%m-%d") if task.due_date else "None"
            
            print(f"{status_icon} ID: {task.id} | "
                  f"Description: {task.description} | "
                  f"Status: {task.status.value} | "
                  f"Priority: {priority_str} | "
                  f"Tags: {tags_str} | "
                  f"Due: {due_str}")