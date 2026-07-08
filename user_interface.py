import sys

from task_manager import TaskManager


class UserInterface:
    def __init__(self):
        self.__tm = TaskManager()
        self.__commands = {
            "list": self.list_all,
            "add": self.add_task,
            "remove": self.remove_tasks,
            "setStatus": self.set_task_status,
            "save": self.save_file,
            "load": self.load_file,
            "exit": self.exit,
            "setName": self.set_task_name,
            "setPriority": self.set_task_priority,
            "help": self.help,
        }

    def main(self):
        print("Type 'help' to get help." )
        while True:
            s = input("> ")
            if len(s) == 0:
                continue
            parts = s.split()
            cmd = parts[0]
            args = parts[1:]

            if cmd in self.__commands:
                self.__commands[cmd](*args)
            else:
                print("Unknown command: " + parts[0])

    def add_task(self, *args):
        status = "open"
        priority = 0
        valid_flags = ["-s", "-p"]

        name_parts = []

        i = 0

        while i < len(args):
            flag = args[i]

            if flag in valid_flags:

                if i + 1 >= len(args):
                    print(f"Error: Flag {flag} needs a value.")
                    return

                value = args[i + 1]

                if value in valid_flags:
                    print(f"Error: Flag {flag} needs a value before {value}.")
                    return

                if flag == "-s":
                    status = value
                elif flag == "-p":
                    try:
                        priority = int(value)
                    except ValueError:
                        print("Error: Priority must be an integer.")
                        return

                i += 2

            else:
                name_parts.append(flag)
                i += 1

        if len(name_parts) == 0:
            print("Error: Task name is needed.")
            return

        name = " ".join(name_parts)

        self.__tm.add_task(name, status, priority)
        

        print(f"Task created: {name} | {status} | {priority}")

    def list_all(self,*args):
        sort_attributes = ["id", "name", "status", "priority"]
        key = "id"

        for arg in args:
            if arg.startswith("sort="):
                sort_by = arg.split("=")[1]

                if len(sort_by) == 0:
                    print("Error: Sort argument expected.")
                    return

                sort_attr = sort_by[1:] if sort_by.startswith("-") else sort_by

                if sort_attr not in sort_attributes:
                    print("Error: incorrect sort attreibute.")
                    return

                key = sort_by

        tasks = self.__tm.get_task(key)

        if len(tasks) == 0:
            print("No")
        else:
            print(*tasks, sep="\n")

    def remove_tasks(self, *args):
        try:
            ids = map(int, args)
        except Exception:
            print("Error: ID's must be an integer")
            return

        if self.__tm.remove_tasks(*ids):
            print("Task removed")
        else:
            print("Error")

    def set_task_status(self, *args):
        if len(args) < 2:
            print("Error: ID's and new status needed.")
            return

        try:
            ids = list(map(int, args[:-1]))
        except Exception:
            print("Error: ID's must be an integer")
            return

        new_status = args[-1]

        if self.__tm.set_task_status(new_status, *ids):
            print("New status set")
        else:
            print("Task not found")

    def save_file(self, *args):
        if len(args) == 0:
            print("Error: Filename needed.")
            return
        filename = args[0] + ".json"
        if self.__tm.save(filename):
            print(f"Tasks saved to {filename}.")

    def load_file(self, *args):
        if len(args) == 0:
            print("Error: Filename needed.")
            return
        filename = args[0] + ".json"
        if self.__tm.load(filename):
            print(f"Tasks loaded from {filename}.")

    def exit(self, *args):
        print("Bye bye...")
        sys.exit(0)

    def set_task_name(self, *args):
        if len(args) < 2:
            print("Error: ID's and new name needed.")
            return

        try:
            ids = list(map(int, args[:-1]))
        except Exception:
            print("Error: ID's must be an integer")
            return

        new_name = args[-1]

        if self.__tm.set_task_name(new_name, *ids):
            print("New name set")
        else:
            print("Task not found")

    def set_task_priority(self, *args):
        if len(args) < 2:
            print("Error: ID's and new priority needed.")
            return

        try:
            ids = list(map(int, args[:-1]))
            new_priority = int(args[-1])
        except Exception:
            print("Error: ID's and priority must be an integer")
            return

        if self.__tm.set_task_priority(new_priority, *ids):
            print("New priority set")
        else:
            print("Task not found")

    def help(self, *args):
        print("Commands:")
        print("list - show all tasks")
        print("add name - add new task")
        print("remove id id ... - remove tasks")
        print("setName id id ... name - set new name for tasks")
        print("setPriority id id ... priority - set new priority for tasks")
        print("setStatus id id ... status - set new status for tasks")
        print("save filename - save tasks to file")
        print("load filename - load tasks from file")
        print("exit - exit from program")
