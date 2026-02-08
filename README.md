# The Evolution of Todo - Phase I

A simple, interactive command-line Todo application that stores tasks only in memory.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with their completion status
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- Case-insensitive commands
- Clean, intuitive console interface

## Getting Started

### Prerequisites

- Python 3.13 or higher

### Running the Application

```bash
cd src
python main.py
```

### Available Commands

- `add`: Add a new task
- `view` or `list`: Display all tasks
- `update`: Update an existing task
- `delete`: Remove a task
- `mark`: Toggle completion status of a task
- `help`: Show available commands
- `exit` or `quit`: Exit the application

### Example Session

```
Welcome to the Todo Console App!
Type 'help' for available commands.

> add
Enter task title: Buy groceries
Enter task description (optional): Need to buy milk, bread, eggs
Task added successfully with ID 1.

> view
1. [ ] Buy groceries - Need to buy milk, bread, eggs

> mark
Enter task ID to toggle: 1
Task 1 marked as complete.

> view
1. [x] Buy groceries - Need to buy milk, bread, eggs

> exit
Data will be lost on exit. Are you sure? (yes/no): yes
Goodbye! Note: All tasks are in-memory and will be lost.
```

## Project Structure

```
.
├── src/
│   ├── __init__.py
│   ├── main.py          # Entry point, CLI loop
│   └── todo_manager.py  # Core logic class
├── tests/
├── README.md
├── CLAUDE.md
└── pyproject.toml
```

## Notes

- All data is stored in memory only and will be lost when the application exits
- Built with Python 3.13+ using only standard library modules
- Follows clean code principles with type hints and docstrings