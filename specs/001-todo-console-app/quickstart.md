# Quickstart Guide: The Evolution of Todo - Phase I (In-Memory Console App)

## Overview
This guide provides instructions for setting up and running the Todo Console App.

## Prerequisites
- Python 3.13 or higher
- UV package manager (optional but recommended)

## Setup

### 1. Clone or Create Project Structure
```
todo-app/
├── src/
│   ├── __init__.py
│   ├── main.py
│   └── todo_manager.py
├── tests/
├── README.md
└── pyproject.toml
```

### 2. Install Dependencies (if any)
Since this project uses only Python standard library, no additional dependencies are required.

If using UV:
```bash
uv sync
```

Or with pip:
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
cd src
python main.py
```

## Usage

### Starting the Application
Run `python main.py` from the src directory to start the interactive console application.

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
Goodbye!
```

## Development

### Running Tests
```bash
python -m pytest tests/
```

### Code Structure
- `main.py`: Contains the CLI loop and user interaction logic
- `todo_manager.py`: Contains the TodoManager class with all business logic
- `tests/`: Contains unit tests for the application

### Adding New Features
1. Update the specification document if needed
2. Modify the TodoManager class to implement new functionality
3. Update the command parser in main.py to handle new commands
4. Add tests for the new functionality
5. Update this quickstart guide if necessary

## Troubleshooting

### Common Issues
- **Command not recognized**: Ensure you're typing commands correctly; they are case-insensitive
- **Invalid ID error**: Verify that the task ID exists before performing operations
- **Empty title error**: Titles are required when adding tasks

### Error Messages
- "Task not found": The specified ID does not exist
- "Title cannot be empty": When adding a task, title is required
- "Invalid command": The entered command is not recognized