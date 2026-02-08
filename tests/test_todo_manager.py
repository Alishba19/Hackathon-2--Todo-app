"""
Unit tests for the TodoManager class.
"""
import unittest
from src.todo_manager import TodoManager


class TestTodoManager(unittest.TestCase):
    """Test cases for the TodoManager class."""

    def setUp(self):
        """Set up a fresh TodoManager instance for each test."""
        self.manager = TodoManager()

    def test_add_task_success(self):
        """Test adding a task successfully."""
        task = self.manager.add_task("Test task", "Test description")
        
        self.assertEqual(task["id"], 1)
        self.assertEqual(task["title"], "Test task")
        self.assertEqual(task["description"], "Test description")
        self.assertFalse(task["completed"])
        self.assertEqual(len(self.manager.tasks), 1)

    def test_add_task_without_description(self):
        """Test adding a task without description."""
        task = self.manager.add_task("Test task")
        
        self.assertEqual(task["id"], 1)
        self.assertEqual(task["title"], "Test task")
        self.assertEqual(task["description"], "")
        self.assertFalse(task["completed"])

    def test_add_task_empty_title_error(self):
        """Test that adding a task with empty title raises ValueError."""
        with self.assertRaises(ValueError):
            self.manager.add_task("")
        
        with self.assertRaises(ValueError):
            self.manager.add_task("   ")

    def test_get_all_tasks(self):
        """Test getting all tasks."""
        task1 = self.manager.add_task("Task 1")
        task2 = self.manager.add_task("Task 2")
        
        tasks = self.manager.get_all_tasks()
        
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0]["id"], 1)
        self.assertEqual(tasks[1]["id"], 2)

    def test_update_task_success(self):
        """Test updating a task successfully."""
        task = self.manager.add_task("Original title", "Original description")
        
        success = self.manager.update_task(task["id"], title="New title")
        
        self.assertTrue(success)
        updated_task = self.manager.tasks[0]
        self.assertEqual(updated_task["title"], "New title")
        self.assertEqual(updated_task["description"], "Original description")

    def test_update_task_partial(self):
        """Test partial updates (only title or only description)."""
        task = self.manager.add_task("Original title", "Original description")
        
        # Update only description
        success = self.manager.update_task(task["id"], description="New description")
        
        self.assertTrue(success)
        updated_task = self.manager.tasks[0]
        self.assertEqual(updated_task["title"], "Original title")
        self.assertEqual(updated_task["description"], "New description")

    def test_update_task_not_found(self):
        """Test updating a non-existent task."""
        success = self.manager.update_task(999, title="New title")
        
        self.assertFalse(success)

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        task = self.manager.add_task("Test task")
        
        success = self.manager.delete_task(task["id"])
        
        self.assertTrue(success)
        self.assertEqual(len(self.manager.tasks), 0)

    def test_delete_task_not_found(self):
        """Test deleting a non-existent task."""
        success = self.manager.delete_task(999)
        
        self.assertFalse(success)

    def test_mark_task_complete_toggle(self):
        """Test toggling task completion status."""
        task = self.manager.add_task("Test task")
        
        # Initially should be False
        self.assertFalse(task["completed"])
        
        # Toggle to True
        success = self.manager.mark_task_complete(task["id"])
        self.assertTrue(success)
        
        updated_task = self.manager.tasks[0]
        self.assertTrue(updated_task["completed"])
        
        # Toggle back to False
        success = self.manager.mark_task_complete(task["id"])
        self.assertTrue(success)
        
        updated_task = self.manager.tasks[0]
        self.assertFalse(updated_task["completed"])

    def test_mark_task_complete_set_status(self):
        """Test setting task completion status explicitly."""
        task = self.manager.add_task("Test task")
        
        # Set to True
        success = self.manager.mark_task_complete(task["id"], completed=True)
        self.assertTrue(success)
        
        updated_task = self.manager.tasks[0]
        self.assertTrue(updated_task["completed"])
        
        # Set to False
        success = self.manager.mark_task_complete(task["id"], completed=False)
        self.assertTrue(success)
        
        updated_task = self.manager.tasks[0]
        self.assertFalse(updated_task["completed"])

    def test_mark_task_complete_not_found(self):
        """Test marking completion status for a non-existent task."""
        success = self.manager.mark_task_complete(999)
        
        self.assertFalse(success)

    def test_format_tasks_for_display(self):
        """Test formatting tasks for display."""
        task1 = self.manager.add_task("Task 1", "Description 1")
        task2 = self.manager.add_task("Task 2", "Description 2")
        
        formatted_tasks = self.manager.format_tasks_for_display()
        
        self.assertEqual(len(formatted_tasks), 2)
        self.assertIn("1. [ ] Task 1 - Description 1", formatted_tasks)
        self.assertIn("2. [ ] Task 2 - Description 2", formatted_tasks)

    def test_format_tasks_truncation(self):
        """Test truncation of long descriptions."""
        long_description = "A" * 60  # 60 characters, longer than 50-char limit
        task = self.manager.add_task("Long task", long_description)
        
        formatted_tasks = self.manager.format_tasks_for_display()
        
        self.assertEqual(len(formatted_tasks), 1)
        self.assertIn("...", formatted_tasks[0])
        self.assertIn("1. [ ] Long task - ", formatted_tasks[0])


if __name__ == "__main__":
    unittest.main()