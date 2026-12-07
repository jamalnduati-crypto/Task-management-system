"""Functions that validate user input for tasks.

Each function returns a tuple: (is_valid, error_message).
When the input is valid, error_message is an empty string.
"""

from datetime import datetime

MAX_TITLE_LENGTH = 50
MAX_DESCRIPTION_LENGTH = 200


def validate_task_title(title):
    """A title must be non-empty and at most 50 characters."""
    if not isinstance(title, str) or not title.strip():
        return False, "Title cannot be empty."
    if len(title.strip()) > MAX_TITLE_LENGTH:
        return False, f"Title must be {MAX_TITLE_LENGTH} characters or fewer."
    return True, ""


def validate_task_description(description):
    """A description must be non-empty and at most 200 characters."""
    if not isinstance(description, str) or not description.strip():
        return False, "Description cannot be empty."
    if len(description.strip()) > MAX_DESCRIPTION_LENGTH:
        return False, f"Description must be {MAX_DESCRIPTION_LENGTH} characters or fewer."
    return True, ""


def validate_due_date(due_date):
    """A due date must be a real date written as YYYY-MM-DD."""
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except (ValueError, AttributeError):
        return False, "Due date must be a real date in the format YYYY-MM-DD."
    return True, ""
