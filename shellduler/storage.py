import json
import os
from .task import Task


def save_tasks(tasks, filepath="data/tasks.json"):
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        os.makedirs(directory)

    tasks_data = [task.to_dict() for task in tasks]

    with open(filepath, 'w') as file:
        json.dump(tasks_data, file, indent=4)


def load_tasks(filepath="data/tasks.json"):
    try:
        with open(filepath, 'r') as file:
            tasks_data = json.load(file)

        return [Task.from_dict(task_dict) for task_dict in tasks_data]

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print(f"Warning: {filepath} is corrupted. Starting with empty task list.")
        return []
