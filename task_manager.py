def add_task(tasks, title, description):
    """Create and add a new task."""

    if not title.strip():
        print("Task title cannot be empty.")
        return False

    task = {
        "id": max((item["id"] for item in tasks), default=0) + 1,
        "title": title.strip(),
        "description": description.strip(),
        "status": "pending"
    }

    tasks.append(task)

    print(f"Task '{task['title']}' added successfully!")
    return True


def view_tasks(tasks):
    """Display all tasks."""

    if not tasks:
        print("\nNo tasks found.")
        return

    print("\n========== ALL TASKS ==========")

    for task in tasks:
        print(f"\nID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Status: {task['status']}")
        print("------------------------------")


def complete_task(tasks, task_id):
    """Mark a task as completed."""

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "completed"
            print("Task completed successfully!")
            return True

    print("Task not found.")
    return False


def delete_task(tasks, task_id):
    """Delete a task using its ID."""

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            print("Task deleted successfully!")
            return True

    print("Task not found.")
    return False


def search_tasks(tasks, keyword):
    """Search tasks using their titles."""

    results = [
        task for task in tasks
        if keyword.lower() in task["title"].lower()
    ]

    if results:
        print("\n========== SEARCH RESULTS ==========")

        for task in results:
            print(
                f"ID: {task['id']} | "
                f"Title: {task['title']} | "
                f"Status: {task['status']}"
            )
    else:
        print("No matching tasks found.")


def filter_tasks(tasks, status):
    """Filter tasks by their status."""

    results = [
        task for task in tasks
        if task["status"] == status
    ]

    if results:
        print(f"\n========== {status.upper()} TASKS ==========")

        for task in results:
            print(f"{task['id']}. {task['title']}")
    else:
        print(f"No {status} tasks found.")


def task_statistics(tasks):
    """Calculate task completion statistics."""

    total = len(tasks)

    completed = sum(
        1 for task in tasks
        if task["status"] == "completed"
    )

    pending = total - completed

    percentage = (completed / total * 100) if total else 0

    print("\n========== TASK STATISTICS ==========")
    print(f"Total tasks: {total}")
    print(f"Completed tasks: {completed}")
    print(f"Pending tasks: {pending}")
    print(f"Completion rate: {percentage:.2f}%")