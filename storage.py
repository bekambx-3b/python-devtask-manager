import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    """Load tasks from the JSON file."""

    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("Warning: Task file contains invalid JSON.")
        return []

    except OSError as error:
        print(f"Error loading tasks: {error}")
        return []


def save_tasks(tasks):
    """Save tasks into the JSON file."""

    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)

        return True

    except OSError as error:
        print(f"Error saving tasks: {error}")
        return False