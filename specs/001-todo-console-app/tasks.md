# Tasks: The Evolution of Todo - Phase I (In-Memory Console App)

## Overview

This document breaks down the implementation of the Todo In-Memory Python Console App into granular, actionable tasks. The tasks are organized by user story priority and follow a logical sequence from setup to implementation of core features, then to polish and testing.

## Task List

### Phase 1: Setup

- [X] T001 Create project structure with src/ and tests/ directories per plan
- [X] T002 Create src/__init__.py file
- [X] T003 Create src/todo_manager.py file with basic class structure
- [X] T004 Create src/main.py file with basic structure
- [X] T005 Create README.md with project description
- [X] T006 Create CLAUDE.md with instructions for AI agents
- [X] T007 Create pyproject.toml for UV package management

### Phase 2: Foundational

- [X] T008 Implement Task data structure in todo_manager.py with required fields
- [X] T009 Implement TodoManager constructor to initialize empty task list
- [X] T010 Implement ID auto-increment mechanism in TodoManager
- [X] T011 Add type hints to TodoManager methods
- [X] T012 Add docstrings to TodoManager class and methods

### Phase 3: US1 - Add Task Feature

- [X] T013 [US1] Implement add_task method in TodoManager with title validation
- [X] T014 [US1] Implement description parameter for add_task method
- [X] T015 [US1] Add auto-assignment of ID starting from 1 in add_task
- [X] T016 [US1] Set default completed status to False in add_task
- [X] T017 [US1] Add CLI command handler for 'add' in main.py
- [X] T018 [US1] Implement prompting for title and description in main.py
- [X] T019 [US1] Connect CLI 'add' command to TodoManager.add_task method

### Phase 4: US2 - View/List Tasks Feature

- [X] T020 [US2] Implement view_tasks method in TodoManager to return all tasks
- [X] T021 [US2] Format task display with ID, status indicator, title, and description
- [X] T022 [US2] Implement truncation for long descriptions in view_tasks
- [X] T023 [US2] Add CLI command handler for 'view' and 'list' in main.py
- [X] T024 [US2] Connect CLI 'view'/'list' commands to TodoManager.view_tasks method

### Phase 5: US3 - Update Task Feature

- [X] T025 [US3] Implement update_task method in TodoManager with ID validation
- [X] T026 [US3] Allow partial updates (title or description only) in update_task
- [X] T027 [US3] Preserve existing values when not provided in update_task
- [X] T028 [US3] Add CLI command handler for 'update' in main.py
- [X] T029 [US3] Implement prompting for task ID, new title, and description in main.py
- [X] T030 [US3] Connect CLI 'update' command to TodoManager.update_task method

### Phase 6: US4 - Delete Task Feature

- [X] T031 [US4] Implement delete_task method in TodoManager with ID validation
- [X] T032 [US4] Remove task from internal list in delete_task
- [X] T033 [US4] Keep IDs of remaining tasks unchanged in delete_task
- [X] T034 [US4] Add CLI command handler for 'delete' in main.py
- [X] T035 [US4] Implement prompting for task ID in main.py
- [X] T036 [US4] Connect CLI 'delete' command to TodoManager.delete_task method

### Phase 7: US5 - Mark Complete Feature

- [X] T037 [US5] Implement mark_task_complete method in TodoManager with ID validation
- [X] T038 [US5] Toggle completion status in mark_task_complete
- [X] T039 [US5] Add CLI command handler for 'mark' in main.py
- [X] T040 [US5] Implement prompting for task ID in main.py
- [X] T041 [US5] Connect CLI 'mark' command to TodoManager.mark_task_complete method

### Phase 8: US6 - Command Support & CLI Loop

- [X] T042 [US6] Implement CLI command loop in main.py
- [X] T043 [US6] Add case-insensitive command recognition
- [X] T044 [US6] Implement 'help' command to show available commands
- [X] T045 [US6] Implement 'exit' and 'quit' commands to terminate the application
- [X] T046 [US6] Add welcome message and command prompt in main.py

### Phase 9: US7 - Error Handling & Validation

- [X] T047 [US7] Add validation for empty title in add_task method
- [X] T048 [US7] Add validation for non-existent task ID in update, delete, mark operations
- [X] T049 [US7] Implement clear error messages for invalid commands
- [X] T050 [US7] Implement clear error messages for missing input
- [X] T051 [US7] Implement clear error messages for invalid IDs
- [X] T052 [US7] Ensure application doesn't crash on bad input

### Phase 10: US8 - Application Lifecycle

- [X] T053 [US8] Add warning message about data loss on exit
- [X] T054 [US8] Implement confirmation prompt before exiting
- [X] T055 [US8] Add goodbye message when exiting
- [X] T056 [US8] Ensure clean exit from the application

### Phase 11: Polish & Cross-Cutting Concerns

- [X] T057 Add input sanitization with str.strip() for user inputs
- [X] T058 Implement consistent formatting for all CLI output
- [X] T059 Add unit tests for TodoManager methods
- [X] T060 Add integration tests for CLI functionality
- [X] T061 Perform code review against PEP 8 guidelines
- [X] T062 Update README.md with usage instructions
- [X] T063 Run full end-to-end test of all features

## Dependencies Graph

Setup → Foundational → US1 → US2 → US3 → US4 → US5 → US6 → US7 → US8 → Polish

US1, US2, US3, US4, US5 can be developed in parallel after Foundational phase is complete.

## Parallel Execution Examples

- After foundational tasks (T008-T012), the five core features (US1-US5) can be developed in parallel:
  - US1 (Add Task): T013-T019
  - US2 (View/List Tasks): T020-T024
  - US3 (Update Task): T025-T030
  - US4 (Delete Task): T031-T036
  - US5 (Mark Complete): T037-T041

## Next Steps

- After tasks: use /sp.implement or execute tasks one by one with AI
- Validate each task completion against acceptance criteria
- Focus on implementing the MVP first (likely US1-US2) before moving to other features