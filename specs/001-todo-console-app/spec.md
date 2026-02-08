# Specification: The Evolution of Todo - Phase I: Todo In-Memory Python Console App

**Feature Branch**: `001-todo-console-app`
**Created**: 2026-02-08
**Status**: Draft
**Input**: User description: "The Evolution of Todo - Phase I: Todo In-Memory Python Console App"

## 1. Overview

Build a simple, interactive command-line Todo list manager that stores tasks only in memory. It demonstrates the basic CRUD-like operations for todos with completion status. This is Phase I of the Todo evolution project, focusing on core functionality in a console application without persistence.

## 2. Goals & Success Criteria

- Create an intuitive command-line interface for managing todo tasks
- Implement the 5 core features: Add, View, Update, Delete, Mark Complete
- Ensure the application is robust with proper error handling
- Demonstrate clean Python 3.13+ code with modular architecture
- Provide a foundation for future phases with persistence and advanced features

## 3. Functional Requirements

### Core Features

- **FR-001**: System MUST allow users to add new tasks with a required title and optional description (Auto-assign unique incremental ID starting from 1)
- **FR-002**: System MUST display all tasks in a numbered list showing ID, title, description (truncated if long), and status ([ ] incomplete or [x] complete)
- **FR-003**: System MUST allow users to update existing tasks by ID, allowing changes to title and/or description while keeping existing values if not provided
- **FR-004**: System MUST allow users to delete tasks by ID
- **FR-005**: System MUST allow users to toggle completion status of tasks by ID (complete ↔ incomplete)

### Command Support

- **FR-006**: System MUST support the following commands: add, view/list, update, delete, mark, help, exit
- **FR-007**: System MUST treat commands as case-insensitive (e.g., "add", "ADD", "Add")
- **FR-008**: System MUST show available commands and brief usage when 'help' is entered

### Input Handling

- **FR-009**: System MUST prompt separately for title and description when adding tasks
- **FR-010**: System MUST ask for ID first when performing update/mark/delete operations
- **FR-011**: System MUST validate that the ID exists before performing update/mark/delete operations
- **FR-012**: System MUST display "Task not found" message if an invalid ID is provided

### Error Handling

- **FR-013**: System MUST display clear error messages for invalid commands without crashing
- **FR-014**: System MUST display clear error messages for missing input without crashing
- **FR-015**: System MUST display clear error messages for invalid IDs without crashing

### Application Lifecycle

- **FR-016**: System MUST run in an infinite loop until user types 'exit' or 'quit'
- **FR-017**: System MUST warn users on exit that data will be lost (since it's in-memory only)
- **FR-018**: System MUST exit cleanly with a goodbye message

## 4. Data Model

### Task Entity

- **Task**: Represents a single todo item with the following attributes:
  - id: integer (unique incremental identifier starting from 1)
  - title: string (required, the main description of the task)
  - description: string (optional, additional details about the task)
  - completed: boolean (indicates whether the task is completed or not)

### Storage

- Tasks are stored as a list of dictionaries in memory: [{'id': int, 'title': str, 'description': str, 'completed': bool}]
- No persistence to files or databases (Phase I requirement)

## 5. User Interface / CLI Flow (example interactions)

### Example Session

```
Welcome to the Todo Console App!
Type 'help' for available commands.

> add
Enter task title: Buy groceries
Enter task description (optional): Need to buy milk, bread, eggs
Task added successfully with ID 1.

> add
Enter task title: Finish report
Enter task description (optional): Complete the quarterly report for team meeting
Task added successfully with ID 2.

> view
1. [ ] Buy groceries - Need to buy milk, bread, eggs
2. [x] Finish report - Complete the quarterly report for team meeting

> mark
Enter task ID to toggle: 2
Task 2 marked as complete.

> view
1. [ ] Buy groceries - Need to buy milk, bread, eggs
2. [x] Finish report - Complete the quarterly report for team meeting

> update
Enter task ID to update: 1
Enter new title (leave blank to keep current): Buy weekly groceries
Enter new description (leave blank to keep current): 
Task 1 updated successfully.

> view
1. [ ] Buy weekly groceries - Need to buy milk, bread, eggs
2. [x] Finish report - Complete the quarterly report for team meeting

> delete
Enter task ID to delete: 1
Task 1 deleted successfully.

> view
2. [x] Finish report - Complete the quarterly report for team meeting

> help
Available commands:
- add: Add a new task
- view/list: Display all tasks
- update: Update an existing task
- delete: Remove a task
- mark: Toggle completion status
- help: Show this help message
- exit/quit: Exit the application

> exit
Data will be lost on exit. Are you sure? (yes/no): yes
Goodbye!
```

## 6. Non-Functional Requirements

- **NFR-001**: Application MUST be compatible with Python 3.13+
- **NFR-002**: Code MUST follow PEP 8 style guidelines
- **NFR-003**: Code MUST include functions/classes with appropriate docstrings
- **NFR-004**: Code SHOULD include type hints where helpful
- **NFR-005**: Application MUST be modular with at least main.py and a task manager module
- **NFR-006**: Application MUST use only standard library modules (no external dependencies)
- **NFR-007**: Application MUST have intuitive console user experience
- **NFR-008**: Application MUST handle all user inputs gracefully without crashing

## 7. Acceptance Criteria

1. Can add 5+ tasks with titles and descriptions
2. View shows correct list with IDs, statuses, titles/descriptions
3. Update changes only specified fields, keeps others unchanged
4. Delete removes task, IDs of remaining tasks stay the same
5. Mark toggles status correctly, reflected in view
6. Invalid ID displays "Task not found" message
7. Exits cleanly with goodbye message
8. No crashes on bad input
9. App feels intuitive for console user
10. Proper error handling for all invalid operations

## 8. Constraints & Assumptions

- Application is strictly in-memory with no persistence (data lost on exit)
- MVP focus on only the 5 core features
- Uses Python 3.13+ with UV package manager
- No external dependencies unless justified
- Interactive CLI loop with commands
- Case-insensitive command processing
- Simple text-based formatting (preferably using only standard library)
- Project structure follows src/ folder for code

## 9. Out of Scope (for Phase I)

- File-based persistence
- Database storage
- Web interface
- Mobile application
- User authentication
- Task categories or tags
- Due dates or scheduling
- Recurring tasks
- Sharing or collaboration features
- Advanced filtering or search capabilities
- Export/import functionality
- Cloud synchronization
