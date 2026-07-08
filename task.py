class Task:
    _tasks_created = 0

    def __init__(self, name, status="open", priority=0):
        self.id = Task._tasks_created
        Task._tasks_created += 1
        self.name = name
        self.status = status
        self.priority = priority

    def __str__(self):
        return f"{self.id} | {self.name} | {self.status} | {self.priority}"
