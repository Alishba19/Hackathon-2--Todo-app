"""
Module containing the TodoManager class for managing todo tasks.
"""
from typing import List, Dict, Optional


class TodoManager:
    """
    Manages a collection of todo tasks in memory.
    """
    
    def __init__(self):
        """Initialize the TodoManager with an empty list of tasks."""
        self.tasks: List[Dict] = []
        self.next_id: int = 1
    
    def _get_next_id(self) -> int:
        """Get the next available ID and increment the counter."""
        next_id = self.next_id
        self.next_id += 1
        return next_id

    def add_task(self, title: str, description: str = "") -> Dict:
        """
        Add a new task to the task list.
        
        Args:
            title (str): The title of the task (required)
            description (str): The description of the task (optional, defaults to "")
            
        Returns:
            Dict: The created task dictionary with id, title, description, and completed status
            
        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        # Strip whitespace from inputs
        title = title.strip()
        description = description.strip()
        
        # Validate that title is not empty
        if not title:
            raise ValueError("Title cannot be empty")
        
        # Create the task dictionary
        task = {
            "id": self._get_next_id(),
            "title": title,
            "description": description,
            "completed": False
        }
        
        # Add the task to the list
        self.tasks.append(task)
        
        # Return the created task
        return task

    def get_all_tasks(self) -> List[Dict]:
        """
        Return a copy of all tasks (to avoid direct mutation).
        
        Returns:
            List[Dict]: A copy of the internal tasks list
        """
        return self.tasks.copy()

    def format_tasks_for_display(self) -> List[str]:
        """
        Format all tasks for display with ID, status indicator, title, and description.
        
        Returns:
            List[str]: Formatted strings representing each task
        """
        formatted_tasks = []
        for task in self.tasks:
            status = "[x]" if task["completed"] else "[ ]"
            description = task["description"] if task["description"] else ""
            # Truncate description if too long
            if len(description) > 50:
                description = description[:47] + "..."
            formatted_task = f"{task['id']}. {status} {task['title']} - {description}"
            formatted_tasks.append(formatted_task)
        return formatted_tasks

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """
        Update an existing task by ID, allowing changes to title and/or description.
        Only provided fields will be updated, others will keep existing values.
        
        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task (if provided)
            description (str, optional): New description for the task (if provided)
            
        Returns:
            bool: True if the task was updated, False if task_id not found
        """
        # Find the task with the given ID
        for task in self.tasks:
            if task["id"] == task_id:
                # Update title if provided
                if title is not None:
                    task["title"] = title.strip()
                
                # Update description if provided
                if description is not None:
                    task["description"] = description.strip()
                
                return True
        
        # Task not found
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            bool: True if the task was deleted, False if task_id not found
        """
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                del self.tasks[i]
                return True
        
        # Task not found
        return False

    def mark_task_complete(self, task_id: int, completed: bool = None) -> bool:
        """
        Toggle or set the completion status of a task by ID.
        
        Args:
            task_id (int): The ID of the task to update
            completed (bool, optional): If provided, sets the status to this value;
                                       otherwise, toggles the current status
            
        Returns:
            bool: True if the task status was updated, False if task_id not found
        """
        for task in self.tasks:
            if task["id"] == task_id:
                if completed is not None:
                    # Set to specific status
                    task["completed"] = completed
                else:
                    # Toggle current status
                    task["completed"] = not task["completed"]
                return True
        
        # Task not found
        return False