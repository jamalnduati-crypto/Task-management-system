"""Functions that validate user input for tasks.

Each function returns True when the input is valid and raises
ValueError with a helpful message when it is not.
"""

from datetime import datetime


def validate_task_title(title):
    """A title must not be empty and must be 50 characters or fewer."""
    if len(title.strip()) == 0:
        raise ValueError("Title cannot be empty.")
    if len(title.strip()) > 50:
        raise ValueError("Title must be 50 characters or fewer.")
    return True


def validate_task_description(description):
    """A description must not be empty and must be 200 characters or fewer."""
    if len(description.strip()) == 0:
        raise ValueError("Description cannot be empty.")
    if len(description.strip()) > 200:
        raise ValueError("Description must be 200 characters or fewer.")
    return True


def validate_due_date(due_date):
    """A due date must be a real date written as YYYY-MM-DD."""
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be a valid date in the format YYYY-MM-DD.") from None
    return True
