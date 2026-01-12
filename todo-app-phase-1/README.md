# Evolution of Todo – Phase I: In-Memory Python Console Application

This is Phase I of the Evolution of Todo project: a pure Python, in-memory, console-based Todo application built with clean architecture principles.

## Features

- **Core Operations**: Add, Delete, Update, List, Mark Complete/Incomplete
- **Intermediate Features**: Priority (High, Medium, Low), Tags/Categories, Search & Filter, Sort (by date, priority, name)
- **Advanced Features**: Due Dates, Recurring Tasks
- **Technical**: Full input validation, proper error handling, 100% testable design

## Prerequisites

- Python 3.11 or higher

## Setup

1. Clone the repository (or copy the project files)
2. Navigate to the project directory
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

To start the application, run:

```bash
cd src
python main.py
```

## Using the Application

The application provides a console-based menu interface:

1. **Add Task**: Add a new task with description, priority, tags, due date, and recurrence pattern
2. **List Tasks**: Display all tasks with their details
3. **Update Task**: Modify an existing task's properties
4. **Delete Task**: Remove a task from the list
5. **Mark Complete/Incomplete**: Change a task's completion status
6. **Search Tasks**: Find tasks by keyword in description
7. **Filter Tasks**: Display tasks matching specific criteria (status, priority, tags)
8. **Sort Tasks**: Arrange tasks in different orders (name, priority, due date, etc.)
9. **Exit**: Quit the application

## Architecture

This application follows clean architecture principles:

- **Domain Layer**: Contains business entities and rules (Task, TaskList)
- **Application Layer**: Contains use cases and services (TaskService, validation)
- **Infrastructure Layer**: Contains implementation details (in-memory repository, CLI interface)

## Testing

To run the tests:

```bash
pytest
```

The application includes comprehensive unit tests for the domain entities and application services.

## Design Decisions

- **In-Memory Storage**: All data is stored only in memory during application runtime
- **Clean Architecture**: Clear separation of concerns between domain, application, and infrastructure layers
- **Validation**: All user inputs are validated according to defined rules
- **Error Handling**: Comprehensive error handling with clear messages
- **Testability**: Designed for 100% testability with business logic isolated from infrastructure concerns