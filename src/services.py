"""
This module provides the core business logic for managing todo items in-memory.
It handles CRUD operations and status updates for todos.
"""
from typing import Dict, List
from src.models import Todo

todos: Dict[int, Todo] = {}
next_id: int = 1

def add_todo(description: str) -> Todo:
    """Adds a new todo to the in-memory store."""
    global next_id
    new_todo: Todo = {
        "id": next_id,
        "description": description,
        "status": "pending"
    }
    todos[next_id] = new_todo
    next_id += 1
    return new_todo

def get_all_todos() -> List[Todo]:
    """Returns a list of all todos."""
    return list(todos.values())

def update_todo(todo_id: int, new_description: str) -> Todo | None:
    """Updates the description of an existing todo."""
    todo = todos.get(todo_id)
    if todo:
        todo["description"] = new_description
    return todo

def delete_todo(todo_id: int) -> bool:
    """Deletes a todo from the in-memory store."""
    if todo_id in todos:
        del todos[todo_id]
        return True
    return False

def mark_todo_complete(todo_id: int) -> Todo | None:
    """Marks a todo as complete."""
    todo = todos.get(todo_id)
    if todo:
        todo["status"] = "complete"
    return todo
