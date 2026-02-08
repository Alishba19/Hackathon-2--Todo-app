# Instructions for AI Agents

This project was built using the Spec-Kit Plus methodology with Claude Code as the AI agent.

## Project Overview

The Evolution of Todo - Phase I is a simple, interactive command-line Todo application that stores tasks only in memory. It demonstrates the basic CRUD-like operations for todos with completion status.

## Architecture

- **Main Components**:
  - `src/main.py`: Contains the CLI loop and command handling
  - `src/todo_manager.py`: Contains the TodoManager class with all business logic

- **Data Model**:
  - Tasks are stored as a list of dictionaries in memory
  - Each task has: id (int), title (str), description (str), completed (bool)

- **Technology Stack**:
  - Python 3.13+
  - Standard library only (no external dependencies)
  - Type hints and docstrings for clarity

## Implementation Notes

- The application follows a class-based design with clear separation of concerns
- The TodoManager class handles all business logic
- The main.py file handles user interaction and CLI commands
- All commands are case-insensitive
- Proper error handling is implemented for invalid inputs
- IDs are auto-incremented starting from 1

## Development Process

This project was developed using the Spec-Kit Plus workflow:
1. Specification (spec.md) - defining requirements
2. Planning (plan.md) - technical approach
3. Task breakdown (tasks.md) - granular implementation steps
4. Implementation - following tasks in sequence

## Extending the Application

Future phases could include:
- Persistence (file-based or database)
- Web interface
- User authentication
- Advanced features (due dates, categories, etc.)