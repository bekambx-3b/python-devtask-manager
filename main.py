from storage import load_tasks, save_tasks

from task_manager import (
    add_task,
    view_tasks,
    complete_task,
    delete_task,
    search_tasks,
    filter_tasks,
    task_statistics
)


def display_menu():
    """Display the application menu."""

    print("\n" + "=" * 40)
    print("       PYTHON DEVTASK MANAGER")
    print("=" * 40)

    print("1. Add New Task")
    print("2. View All Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Search Tasks")
    print("6. Filter Tasks")
    print("7. Task Statistics")
    print("0. Exit")

    print("=" * 40)


def get_task_id():
    """Get a valid numeric task ID."""

    try:
        return int(input("Enter task ID: "))

    except ValueError:
        print("Invalid input! Please enter a number.")
        return None


def main():
    """Run the application."""

    tasks = load_tasks()

    print("\nWelcome to Python DevTask Manager!")

    while True:
        display_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":

            title = input("Enter task title: ")
            description = input("Enter task description: ")

            if add_task(tasks, title, description):
                save_tasks(tasks)

        elif choice == "2":

            view_tasks(tasks)

        elif choice == "3":

            task_id = get_task_id()

            if task_id is not None:
                if complete_task(tasks, task_id):
                    save_tasks(tasks)

        elif choice == "4":

            task_id = get_task_id()

            if task_id is not None:
                if delete_task(tasks, task_id):
                    save_tasks(tasks)

        elif choice == "5":

            keyword = input("Enter search keyword: ")
            search_tasks(tasks, keyword)

        elif choice == "6":

            print("1. Pending")
            print("2. Completed")

            status_choice = input("Choose status: ").strip()

            if status_choice == "1":
                filter_tasks(tasks, "pending")

            elif status_choice == "2":
                filter_tasks(tasks, "completed")

            else:
                print("Invalid status selection.")

        elif choice == "7":

            task_statistics(tasks)

        elif choice == "0":

            print("Thank you for using DevTask Manager!")
            break

        else:

            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()