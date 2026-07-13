from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)


def add_task(tasks):
    title = input("Enter task title: ")
    if not validate_task_title(title):
        return

    description = input("Enter description: ")
    if not validate_task_description(description):
        return

    due_date = input("Enter due date (YYYY-MM-DD): ")
    if not validate_due_date(due_date):
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    }

    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(tasks):
    if len(tasks) == 0:
        print("No tasks available.")
        return

    for i, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{i}. {task['title']} ({status})")

    try:
        choice = int(input("Enter task number to mark complete: "))

        if 1 <= choice <= len(tasks):
            tasks[choice - 1]["completed"] = True
            print("Task marked as complete.")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def view_pending_tasks(tasks):
    pending = False

    for task in tasks:
        if not task["completed"]:
            pending = True
            print("--------------------------")
            print("Title:", task["title"])
            print("Description:", task["description"])
            print("Due Date:", task["due_date"])

    if not pending:
        print("No pending tasks.")


def calculate_progress(tasks):
    if len(tasks) == 0:
        print("No tasks available.")
        return

    completed = 0

    for task in tasks:
        if task["completed"]:
            completed += 1

    progress = (completed / len(tasks)) * 100

    print(f"Progress: {progress:.2f}%")