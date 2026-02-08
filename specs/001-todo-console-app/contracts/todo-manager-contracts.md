# API Contracts: The Evolution of Todo - Phase I (In-Memory Console App)

## Overview
This document defines the internal API contracts for the Todo Console App. Since this is a console application without external APIs, these contracts define the internal method interfaces within the TodoManager class.

## TodoManager Class Interface

### Constructor
```python
def __init__(self):
    """
    Initializes a new TodoManager instance.
    Sets up an empty list to store tasks.
    """
```

### Add Task
```python
def add_task(self, title: str, description: str = "") -> dict:
    """
    Adds a new task to the list.
    
    Args:
        title (str): The title of the task (required)
        description (str): The description of the task (optional)
        
    Returns:
        dict: The newly created task dictionary
        
    Raises:
        ValueError: If title is empty or contains only whitespace
    """
```

### View Tasks
```python
def view_tasks(self) -> list:
    """
    Returns a list of all tasks.
    
    Returns:
        list: A list of task dictionaries, sorted by ID
    """
```

### Update Task
```python
def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
    """
    Updates an existing task by ID.
    
    Args:
        task_id (int): The ID of the task to update
        title (str, optional): New title for the task (if provided)
        description (str, optional): New description for the task (if provided)
        
    Returns:
        bool: True if the task was updated, False if task_id not found
    """
```

### Delete Task
```python
def delete_task(self, task_id: int) -> bool:
    """
    Deletes a task by ID.
    
    Args:
        task_id (int): The ID of the task to delete
        
    Returns:
        bool: True if the task was deleted, False if task_id not found
    """
```

### Mark Task Complete
```python
def mark_task_complete(self, task_id: int, completed: bool = None) -> bool:
    """
    Toggles or sets the completion status of a task by ID.
    
    Args:
        task_id (int): The ID of the task to update
        completed (bool, optional): If provided, sets the status to this value;
                                   otherwise, toggles the current status
        
    Returns:
        bool: True if the task status was updated, False if task_id not found
    """
```

### Get Task by ID
```python
def get_task_by_id(self, task_id: int) -> dict:
    """
    Retrieves a task by its ID.
    
    Args:
        task_id (int): The ID of the task to retrieve
        
    Returns:
        dict: The task dictionary if found, None otherwise
    """
```

## CLI Interface

### Command Processing
```python
def process_command(self, command: str, args: list = None) -> str:
    """
    Processes a command from the CLI.
    
    Args:
        command (str): The command to process
        args (list, optional): Arguments for the command
        
    Returns:
        str: Response message to display to the user
    """
```