"""Functions for adding, completing, viewing and measuring tasks."""

from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)


def add_task(tasks, title, description, due_date):
    """Validate the input and add a new task. Returns True if it was added."""
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as error:
        print(f"Error: {error}")
        return False

    tasks.append({
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    })
    print("Task added successfully.")
    return True


def mark_task_as_complete(tasks, title):
    """Mark the task with the given title as completed. Returns True if found."""
    for task in tasks:
        if task["title"].lower() == title.strip().lower():
            task["completed"] = True
            print("Task marked as complete.")
            return True
    print("Task not found.")
    return False


def view_pending_tasks(tasks):
    """Print every task that is not completed and return them as a list."""
    pending = [task for task in tasks if not task["completed"]]
    if not pending:
        print("No pending tasks.")
    for number, task in enumerate(pending, start=1):
        print(f"{number}. {task['title']} - {task['description']} (due {task['due_date']})")
    return pending


def calculate_progress(tasks):
    """Return the percentage of completed tasks (0.0 when there are no tasks)."""
    if not tasks:
        return 0.0
    completed = sum(1 for task in tasks if task["completed"])
    return completed / len(tasks) * 100
