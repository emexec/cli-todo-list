import json

from task import Task


class TaskManager:
    def __init__(self):
        self.__tasks = []

    def add_task(self, name, status="open", priority=0):
        self.__tasks.append(Task(name, status, priority))

    def get_task(self, key="id"):
        lst = self.__tasks[:]
        rev = key.startswith("-")
        key = key[1:] if rev else key

        lst.sort(key=lambda task: task.__dict__[key], reverse=rev)

        return lst

    def print_tasks(self):
        for task in self.__tasks:
            print(task)

    def remove_tasks(self, *taskId):
        values = [task for task in self.__tasks if task.id in taskId]
        print(taskId)
        if None not in values:
            for task in values:
                self.__tasks.remove(task)
            return True
        else:
            return False

    def set_task_status(self, newStatus, *taskId):
        values = [task for task in self.__tasks if task.id in taskId]

        if len(values) != 0:
            for task in values:
                task.status = newStatus
            return True
        else:
            return False

    def save(self, filename):
        task_data = [task.__dict__ for task in self.__tasks]
        try:
            with open(filename, "w") as file:
                json.dump(task_data, file, indent=4)
            return True
        except Exception as e:
            print(f"Error while saving a file: {e}")
            return False

    def load(self, filename):
        try:
            with open(filename, "r") as file:
                task_data = json.load(file)

            tasks = []
            for data in task_data:
                task = Task(data["name"], data["status"], data["priority"])
                task.id = data["id"]
                tasks.append(task)

            if len(tasks) != 0:
                Task._tasks_created = max([task.id for task in tasks]) + 1
            else:
                Task._tasks_created = 0

            self.__tasks = tasks
            return True
        except Exception as e:
            print(f"Error while loading a file: {e}")
            return False
        
    def set_task_name(self, newName, *taskId):
        values = [task for task in self.__tasks if task.id in taskId]

        if len(values) != 0:
            for task in values:
                task.name = newName
            return True
        else:
            return False

    def set_task_priority(self, newPriority, *taskId):
        values = [task for task in self.__tasks if task.id in taskId]

        if len(values) != 0:
            for task in values:
                task.priority = newPriority
            return True
        else:
            return False
        