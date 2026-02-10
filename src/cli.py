"""
This module handles the command-line interface (CLI) for the Todo application.
It displays menus, takes user input, and interacts with the services layer.
"""
from src import services

def _get_todo_id_input(prompt: str) -> int | None:
    """Helper function to get and validate todo ID input."""
    while True:
        try:
            todo_id_str = input(prompt)
            return int(todo_id_str)
        except ValueError:
            print("Invalid input. Please enter a number for the Todo ID.")
        except EOFError: # Handles Ctrl+D/Ctrl+Z in some terminals
            return None

def show_menu():
    """Displays the main menu and handles user input."""
    while True:
        print("\n--- Todo List Menu ---")
        print("1. Add a new todo")
        print("2. View all todos")
        print("3. Update a todo")
        print("4. Delete a todo")
        print("5. Mark a todo as complete")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            description = input("Enter the todo description: ")
            if description:
                new_todo = services.add_todo(description)
                print(f"Todo added: [ID: {new_todo['id']}] {new_todo['description']} (Status: {new_todo['status']})")
            else:
                print("Description cannot be empty.")
        elif choice == '2':
            all_todos = services.get_all_todos()
            if not all_todos:
                print("No todos yet!")
            else:
                print("\n--- Your Todos ---")
                for todo in all_todos:
                    print(f"[ID: {todo['id']}] {todo['description']} (Status: {todo['status']})")
        elif choice == '3':
            todo_id = _get_todo_id_input("Enter the ID of the todo to update: ")
            if todo_id is not None:
                new_description = input("Enter the new description: ")
                if new_description:
                    updated_todo = services.update_todo(todo_id, new_description)
                    if updated_todo:
                        print(f"Todo updated: [ID: {updated_todo['id']}] {updated_todo['description']} (Status: {updated_todo['status']})")
                    else:
                        print(f"Todo with ID {todo_id} not found.")
                else:
                    print("Description cannot be empty.")
        elif choice == '4':
            todo_id = _get_todo_id_input("Enter the ID of the todo to delete: ")
            if todo_id is not None:
                if services.delete_todo(todo_id):
                    print(f"Todo with ID {todo_id} deleted.")
                else:
                    print(f"Todo with ID {todo_id} not found.")
        elif choice == '5':
            todo_id = _get_todo_id_input("Enter the ID of the todo to mark as complete: ")
            if todo_id is not None:
                completed_todo = services.mark_todo_complete(todo_id)
                if completed_todo:
                    print(f"Todo with ID {todo_id} marked as complete: [ID: {completed_todo['id']}] {completed_todo['description']} (Status: {completed_todo['status']})")
                else:
                    print(f"Todo with ID {todo_id} not found.")
        elif choice == '6':
            print("Goodbye!")
            exit()
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
