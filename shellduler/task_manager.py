from datetime import datetime
from .task import Task
from .storage import save_tasks, load_tasks


class TaskManager:
    """Manages all tasks - add, delete, filter, and persist tasks."""

    def __init__(self, filepath="data/tasks.json"):
        self.filepath = filepath
        self.tasks = load_tasks(filepath)

    def _save(self):
        save_tasks(self.tasks, self.filepath)

    def add_task(self, title, due_date=None, category="General"):
        new_task = Task(title, due_date, category)
        self.tasks.append(new_task)
        self._save()
        return new_task

    def delete_task(self, task_id):
        original_length = len(self.tasks)
        self.tasks = [task for task in self.tasks if task.id != task_id]

        if len(self.tasks) < original_length:
            self._save()
            return True
        return False

    def get_all_tasks(self):
        return self.tasks

    def get_task_by_id(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def mark_task_finished(self, task_id):
        task = self.get_task_by_id(task_id)
        if task:
            task.mark_finished()
            self._save()
            return True
        return False

    def mark_task_unfinished(self, task_id):
        task = self.get_task_by_id(task_id)
        if task:
            task.not_finished()
            self._save()
            return True
        return False

    def get_todays_tasks(self):
        today = datetime.now().strftime("%Y-%m-%d")
        return [task for task in self.tasks if task.due_date == today]

    def get_overdue_tasks(self):
        return [task for task in self.tasks if task.is_overdue()]

    def get_tasks_by_category(self, category):
        return [task for task in self.tasks if task.category == category]