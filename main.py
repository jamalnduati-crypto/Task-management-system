"""Menu-based task management program."""

from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
)

MENU = """
===== TASK MANAGER =====
1. Add a task
2. Mark a task as complete
3. View pending tasks
4. View progress
5. Quit
"""


def main():
    tasks = []

    while True:
        print(MENU)
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            title = input("Title: ")
            description = input("Description: ")
            due_date = input("Due date (YYYY-MM-DD): ")
            _, message = add_task(tasks, title, description, due_date)
            print(message)
        elif choice == "2":
            title = input("Title of the task to complete: ")
            if mark_task_as_complete(tasks, title):
                print("Task marked as complete.")
            else:
                print("No task found with that title.")
        elif choice == "3":
            view_pending_tasks(tasks)
        elif choice == "4":
            print(f"Progress: {calculate_progress(tasks):.1f}% complete")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
