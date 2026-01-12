"""
Main entry point for the Todo application.
"""
from src.infrastructure.adapters.in_memory_task_repository import InMemoryTaskRepository
from src.application.services.task_service import TaskService
from src.application.use_cases.add_task import AddTaskUseCase
from src.application.use_cases.delete_task import DeleteTaskUseCase
from src.application.use_cases.update_task import UpdateTaskUseCase
from src.application.use_cases.list_tasks import ListTasksUseCase
from src.application.use_cases.complete_task import CompleteTaskUseCase
from src.application.use_cases.search_tasks import SearchTasksUseCase
from src.application.use_cases.filter_tasks import FilterTasksUseCase
from src.application.use_cases.sort_tasks import SortTasksUseCase
from src.infrastructure.cli.menu import Menu


def main():
    """Main function to run the Todo application."""
    # Initialize the repository
    task_repository = InMemoryTaskRepository()
    
    # Initialize the service
    task_service = TaskService(task_repository)
    
    # Initialize use cases
    add_task_uc = AddTaskUseCase(task_service)
    delete_task_uc = DeleteTaskUseCase(task_service)
    update_task_uc = UpdateTaskUseCase(task_service)
    list_tasks_uc = ListTasksUseCase(task_service)
    complete_task_uc = CompleteTaskUseCase(task_service)
    search_tasks_uc = SearchTasksUseCase(task_service)
    filter_tasks_uc = FilterTasksUseCase(task_service)
    sort_tasks_uc = SortTasksUseCase(task_service)
    
    # Initialize the menu
    menu = Menu(
        add_task_uc=add_task_uc,
        delete_task_uc=delete_task_uc,
        update_task_uc=update_task_uc,
        list_tasks_uc=list_tasks_uc,
        complete_task_uc=complete_task_uc,
        search_tasks_uc=search_tasks_uc,
        filter_tasks_uc=filter_tasks_uc,
        sort_tasks_uc=sort_tasks_uc
    )
    
    # Run the application
    print("Starting Todo Application...")
    running = True
    
    while running:
        menu.display_menu()
        choice = input("Enter your choice: ").strip()
        running = menu.handle_choice(choice)


if __name__ == "__main__":
    main()