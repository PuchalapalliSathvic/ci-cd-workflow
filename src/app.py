import json
import os
import sys
from datetime import datetime


TASKS_FILE = "tasks.json"


def load_tasks():
    """Load tasks from the JSON file."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    """Save tasks to the JSON file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(title):
    """Add a new task."""
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added: '{title}'")


def list_tasks():
    """List all tasks."""
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one with: python app.py add 'task name'")
        return
    print("\n--- Your To-Do List ---")
    for task in tasks:
        status = "✓" if task["done"] is True else "○"
        print(f"  [{status}] {task['id']}. {task['title']}  ({task['created_at']})")
    print(f"\nTotal: {len(tasks)} task(s)")


def complete_task(task_id):
    """Mark a task as done."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print(f"Task {task_id} marked as done!")
            return
    print(f"Task {task_id} not found.")


def delete_task(task_id):
    """Delete a task by ID."""
    tasks = load_tasks()
    updated = [t for t in tasks if t["id"] != task_id]
    if len(updated) == len(tasks):
        print(f"Task {task_id} not found.")
        return
    save_tasks(updated)
    print(f"Task {task_id} deleted.")


def main():
    """Main entry point — simple CLI."""
    args = sys.argv[1:]
    if not args:
        print("Usage:")
        print("  python app.py add 'task title'")
        print("  python app.py list")
        print("  python app.py done <id>")
        print("  python app.py delete <id>")
        return
    command = args[0]
    if command == "add" and len(args) > 1:
        add_task(args[1])
    elif command == "list":
        list_tasks()
    elif command == "done" and len(args) > 1:
        complete_task(int(args[1]))
    elif command == "delete" and len(args) > 1:
        delete_task(int(args[1]))
    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
