"""
Integration tests for the CLI functionality.
"""
import unittest
import sys
import os
# Add the src directory to the path so we can import from it
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from unittest.mock import patch, MagicMock
from io import StringIO
from todo_manager import TodoManager


class TestCLIIntegration(unittest.TestCase):
    """Integration tests for CLI functionality."""

    def setUp(self):
        """Set up a fresh TodoManager instance for each test."""
        self.manager = TodoManager()

    @patch('builtins.input')
    def test_add_task_through_cli_flow(self, mock_input):
        """Test adding a task through the CLI flow."""
        # Mock user inputs
        mock_input.side_effect = ["Test Title", "Test Description"]
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Call the function that handles adding a task
        from main import handle_add_task
        handle_add_task(self.manager)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify the output
        output = captured_output.getvalue()
        self.assertIn("Task added successfully", output)
        
        # Verify the task was added to the manager
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["title"], "Test Title")
        self.assertEqual(tasks[0]["description"], "Test Description")

    @patch('builtins.input')
    def test_view_tasks_through_cli_flow(self, mock_input):
        """Test viewing tasks through the CLI flow."""
        # Add a task first
        self.manager.add_task("Test Task", "Test Description")
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Call the function that handles viewing tasks
        from main import handle_view_tasks
        handle_view_tasks(self.manager)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify the output contains the task
        output = captured_output.getvalue()
        self.assertIn("Test Task", output)
        self.assertIn("[ ]", output)  # Incomplete status

    @patch('builtins.input')
    def test_update_task_through_cli_flow(self, mock_input):
        """Test updating a task through the CLI flow."""
        # Add a task first
        task = self.manager.add_task("Original Title", "Original Description")
        
        # Mock user inputs for update
        mock_input.side_effect = [str(task["id"]), "Updated Title", ""]
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Call the function that handles updating a task
        from main import handle_update_task
        handle_update_task(self.manager)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify the output
        output = captured_output.getvalue()
        self.assertIn("updated successfully", output)
        
        # Verify the task was updated in the manager
        updated_task = self.manager.get_all_tasks()[0]
        self.assertEqual(updated_task["title"], "Updated Title")
        self.assertEqual(updated_task["description"], "Original Description")

    @patch('builtins.input')
    def test_delete_task_through_cli_flow(self, mock_input):
        """Test deleting a task through the CLI flow."""
        # Add a task first
        task = self.manager.add_task("Test Task", "Test Description")
        
        # Mock user input for task ID
        mock_input.return_value = str(task["id"])
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Call the function that handles deleting a task
        from main import handle_delete_task
        handle_delete_task(self.manager)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify the output
        output = captured_output.getvalue()
        self.assertIn("deleted successfully", output)
        
        # Verify the task was removed from the manager
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 0)

    @patch('builtins.input')
    def test_mark_task_through_cli_flow(self, mock_input):
        """Test marking a task through the CLI flow."""
        # Add a task first
        task = self.manager.add_task("Test Task", "Test Description")
        
        # Mock user input for task ID
        mock_input.return_value = str(task["id"])
        
        # Capture printed output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        # Call the function that handles marking a task
        from main import handle_mark_task
        handle_mark_task(self.manager)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify the output
        output = captured_output.getvalue()
        self.assertIn("marked as", output)
        
        # Verify the task status was updated in the manager
        updated_task = self.manager.get_all_tasks()[0]
        self.assertTrue(updated_task["completed"])


if __name__ == "__main__":
    unittest.main()