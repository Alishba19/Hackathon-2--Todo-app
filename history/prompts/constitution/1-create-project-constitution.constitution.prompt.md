---
id: 1
title: create-project-constitution
stage: constitution
date_iso: 2026-02-08
surface: agent
model: Qwen Code
feature: none
branch: main
user: User
command: /sp.constitution
labels:
  - constitution
  - setup
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - .specify/memory/constitution.md
tests_yaml: []
prompt_text: |
  /sp.constitution You are an expert in spec-driven software development. Generate a "constitution.md" file for a hackathon project called "The Evolution of Todo" - Phase I: Todo In-Memory Python Console App. This constitution file should serve as the high-level guiding document for the project, defining its objectives, constraints, architecture principles, development process, and rules for using spec-driven development with Spec-Kit Plus and Claude Code.

  Structure the output strictly as a Markdown file with the following sections:

  1. **Project Overview**: Describe the project's goal, phase (Phase I: In-Memory Console App), and evolution concept (starting simple, building to more complex phases).

  2. **Core Principles**:

     - Emphasize spec-driven development: Specs must be written first, stored in specs_history folder, and used to generate code.

     - Clean code: Follow PEP 8, modular structure, error handling.

     - MVP Focus: Implement only the 5 basic features (Add Task, Delete Task, Update Task, View Task List, Mark as Complete).

     - In-Memory Only: No persistence; use lists or dicts for storage.

  3. **Technology Stack**:

     - UV for package management.

     - Python 3.13+.

     - Spec-Kit Plus for spec writing and validation.

     - Claude Code for AI-assisted code generation from specs.

     - No external dependencies beyond stdlib unless justified in specs.

  4. **Functional Requirements**:

     - Detail the 5 basic features briefly, including inputs/outputs (e.g., Add Task: Prompt for title and description, assign ID).

     - Non-Functional: Console-based, interactive loop, status indicators (e.g., [ ] or [x]).

  5. **Project Structure**:

     - GitHub repo layout: constitution.md, specs_history/ (with versioned specs), src/ (Python files), README.md (setup instructions).

     - Commit Guidelines: Spec commits before code commits.

  6. **Development Process**:

     - Step 1: Write initial spec for a feature in specs_history.

     - Step 2: Use Spec-Kit Plus/Claude to generate/validate code.

     - Step 3: Implement and test in console.

     - Step 4: Iterate with spec updates.

  7. **Constraints and Assumptions**:

     - Hackathon time: Keep simple.

     - Assumptions: Users are familiar with CLI; data lost on exit.
response_text: |
  I've created the constitution file for your hackathon project "The Evolution of Todo" - Phase I: Todo In-Memory Python Console App. The constitution includes:

  1. Core Principles emphasizing spec-driven development, clean code standards, MVP focus, in-memory storage only, minimal dependencies, and interactive console experience
  2. Technology stack specifying Python 3.13+, UV, Spec-Kit Plus, and Claude Code
  3. Development process outlining Phase I requirements and future phases
  4. Functional requirements detailing the 5 core features
  5. Project structure with directory layout and commit guidelines
  6. Constraints and assumptions for the hackathon project
  7. Governance section with amendment procedures

  The constitution follows the template structure while incorporating all the specific requirements you provided. It's saved at .specify/memory/constitution.md.
outcome: |
  Successfully created the project constitution file with all required sections and principles for the hackathon project.
evaluation: |
  The constitution file meets all requirements specified in the prompt, with appropriate sections covering principles, technology stack, development process, and constraints.
---

# Constitution: Create Project Constitution

## Summary of Changes
Created the initial constitution file for the "The Evolution of Todo" hackathon project, establishing core principles, technology stack, development process, and governance guidelines.

## Files Modified
- `.specify/memory/constitution.md`: Created the complete constitution document with all required sections

## Validation
- All required sections included as per user specifications
- Core principles properly defined
- Technology stack aligned with requirements
- Development process outlined for Phase I and future phases
- Proper governance section included