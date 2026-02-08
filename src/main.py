"""
Main entry point for the Todo Console App.
Implements the CLI loop and command handling.
"""
from todo_manager import TodoManager


def main():
    """Main function to run the Todo Console App."""
    print("Welcome to the Todo Console App!")
    print("Type 'help' for available commands.")
    
    manager = TodoManager()
    
    # Main CLI loop
    while True:
        command = input("\n> ").strip().lower()
        
        if command == 'exit' or command == 'quit':
            confirm = input("Data will be lost on exit. Are you sure? (yes/no): ").strip().lower()
            if confirm == 'yes' or confirm == 'y':
                print("Goodbye! Note: All tasks are in-memory and will be lost.")
                break
            else:
                print("Exit cancelled.")
        elif command == 'help':
            print_help()
        elif command == 'add':
            handle_add_task(manager)
        elif command == 'view' or command == 'list':
            handle_view_tasks(manager)
        elif command == 'update':
            handle_update_task(manager)
        elif command == 'delete':
            handle_delete_task(manager)
        elif command == 'mark':
            handle_mark_task(manager)
        else:
            print(f"Unknown command: {command}. Type 'help' for available commands.")


def print_help():
    """Print the list of available commands."""
    print("Available commands:")
    print("- add: Add a new task")
    print("- view/list: Display all tasks")
    print("- update: Update an existing task")
    print("- delete: Remove a task")
    print("- mark: Toggle completion status")
    print("- help: Show this help message")
    print("- exit/quit: Exit the application")


def handle_add_task(manager):
    """Handle the 'add' command by prompting for task details."""
    try:
        title = input("Enter task title: ").strip()
        description = input("Enter task description (optional): ").strip()
        
        task = manager.add_task(title, description)
        print(f"Task added successfully with ID {task['id']}.")
    except ValueError as e:
        print(f"Error: {e}")


def handle_view_tasks(manager):
    """Handle the 'view' or 'list' command by displaying all tasks."""
    formatted_tasks = manager.format_tasks_for_display()
    
    if not formatted_tasks:
        print("No tasks found.")
    else:
        for task_str in formatted_tasks:
            print(task_str)


def handle_update_task(manager):
    """Handle the 'update' command by prompting for task ID and new details."""
    try:
        task_id_input = input("Enter task ID to update: ").strip()
        if not task_id_input.isdigit():
            print("Error: Task ID must be a number.")
            return
        
        task_id = int(task_id_input)
        
        # Check if task exists
        tasks = manager.get_all_tasks()
        task_exists = any(task['id'] == task_id for task in tasks)
        if not task_exists:
            print("Error: Task not found.")
            return
        
        current_task = next(task for task in tasks if task['id'] == task_id)
        
        new_title = input(f"Enter new title (leave blank to keep '{current_task['title']}'): ").strip()
        new_description = input(f"Enter new description (leave blank to keep current): ").strip()
        
        # Prepare update parameters
        update_params = {}
        if new_title:
            update_params['title'] = new_title
        if new_description:
            update_params['description'] = new_description
        
        # Only update if there are changes
        if update_params:
            success = manager.update_task(task_id, **update_params)
            if success:
                print(f"Task {task_id} updated successfully.")
            else:
                print("Error: Failed to update task.")
        else:
            print("No changes made to the task.")
    
    except Exception as e:
        print(f"Error: {e}")


def handle_delete_task(manager):
    """Handle the 'delete' command by prompting for task ID and deleting the task."""
    try:
        task_id_input = input("Enter task ID to delete: ").strip()
        if not task_id_input.isdigit():
            print("Error: Task ID must be a number.")
            return
        
        task_id = int(task_id_input)
        
        # Check if task exists
        tasks = manager.get_all_tasks()
        task_exists = any(task['id'] == task_id for task in tasks)
        if not task_exists:
            print("Error: Task not found.")
            return
        
        success = manager.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully.")
        else:
            print("Error: Failed to delete task.")
    
    except Exception as e:
        print(f"Error: {e}")


def handle_mark_task(manager):
    """Handle the 'mark' command by prompting for task ID and toggling completion status."""
    try:
        task_id_input = input("Enter task ID to toggle: ").strip()
        if not task_id_input.isdigit():
            print("Error: Task ID must be a number.")
            return
        
        task_id = int(task_id_input)
        
        # Check if task exists
        tasks = manager.get_all_tasks()
        task_exists = any(task['id'] == task_id for task in tasks)
        if not task_exists:
            print("Error: Task not found.")
            return
        
        success = manager.mark_task_complete(task_id)
        if success:
            # Find the task to get its new status
            task = next(task for task in tasks if task['id'] == task_id)
            status = "complete" if task['completed'] else "incomplete"
            print(f"Task {task_id} marked as {status}.")
        else:
            print("Error: Failed to update task status.")
    
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()