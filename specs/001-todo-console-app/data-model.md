# Data Model: The Evolution of Todo - Phase I (In-Memory Console App)

## Overview
This document defines the data structures and relationships for the Todo Console App.

## Entities

### Task
The primary entity representing a single todo item.

**Fields**:
- `id`: integer (required, unique, auto-incremented starting from 1)
- `title`: string (required, the main description of the task)
- `description`: string (optional, additional details about the task)
- `completed`: boolean (required, indicates whether the task is completed or not)

**Validation Rules**:
- `id` must be unique within the application
- `id` must be a positive integer
- `title` must not be empty or only whitespace
- `completed` must be a boolean value

**State Transitions**:
- A task can transition from incomplete (completed=False) to complete (completed=True) via the mark command
- A task can transition from complete (completed=True) to incomplete (completed=False) via the mark command

**Relationships**:
- Tasks are stored in a list within the TodoManager class
- Each task has a unique ID that remains constant throughout its lifecycle

## Data Storage

### In-Memory Storage
Tasks are stored as a list of dictionaries in memory:
```python
tasks = [
    {'id': 1, 'title': 'Sample task', 'description': 'Sample description', 'completed': False},
    {'id': 2, 'title': 'Another task', 'description': '', 'completed': True}
]
```

### ID Management
- IDs are auto-assigned starting from 1
- IDs are incremented for each new task
- Deleted task IDs are not reused to maintain consistency
- The highest ID is tracked to ensure proper incrementation

## Operations

### Create (Add Task)
- Validate that title is not empty
- Auto-assign the next available ID
- Set completed to False by default
- Add the new task to the list

### Read (View Tasks)
- Return all tasks in the list
- Format for display with ID, status indicator, title, and description

### Update (Modify Task)
- Locate task by ID
- Update only the fields provided (partial update)
- Preserve existing values for fields not provided

### Delete (Remove Task)
- Locate task by ID
- Remove the task from the list
- Keep IDs of remaining tasks unchanged

### Toggle Completion (Mark Task)
- Locate task by ID
- Toggle the completed status (True ↔ False)