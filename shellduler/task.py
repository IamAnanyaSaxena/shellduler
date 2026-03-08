from datetime import datetime
import uuid

class Task:
    #Represents a single task in the planner
    def __init__(self, title, due_date=None, category="General", finished=False, task_id=None):
        """
        Initialize a new task.

        Args:
            title (str): The task title/description
            due_date (str): Due date in 'YYYY-MM-DD' format (optional)
            category (str): Task category (default: "General")
            finished (bool): Whether task is done (default: False)
            task_id (str): Unique ID (auto-generated if not provided)
        """

        self.id = task_id if task_id else str(uuid.uuid4())
        self.title = title
        self.due_date = due_date
        self.category = category
        self.finished = finished
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


    def mark_finished(self):
        #Mark the task as done
        self.finished = True

    def not_finished(self):
        #Mark task not done
        self.finished = False

    def is_overdue(self):
        #Checks if the task is overdue
        if not self.due_date or self.finished:
            return False

        try:
            due = datetime.strptime(self.due_date, "%Y-%m-%d")
            return datetime.now() > due
        except ValueError:
            return False

    def __str__(self):
        #Return a string representation of the task
        status = "✓" if self.finished else "○"
        due_str = f"Due: {self.due_date}" if self.due_date else "No due date"
        return f"[{status}] {self.title} ({due_str}) [{self.category}]"

    def to_dict(self):
        #Convert task to dictionary for JSON storage
        return {
            "id": self.id,
            "title": self.title,
            "due_date": self.due_date,
            "category": self.category,
            "finished": self.finished,
            "created_at": self.created_at
        }

    @staticmethod
    def from_dict(data):
        #Create a Task object from a dictionary
        return Task(
            title=data["title"],
            due_date=data.get("due_date"),
            category=data.get("category", "General"),
            finished=data.get("finished", False),
            task_id=data.get("id")
        )
