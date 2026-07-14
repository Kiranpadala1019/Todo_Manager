# manager.py

from storage import Storage


class TaskManager:

    def __init__(self):
        self.storage = Storage()
        self.tasks = self.storage.load()

    def add_task(self, title):

        from task import Task

        task = Task(title)

        self.tasks.append(task)

        self.storage.save(self.tasks)

        print("Task added successfully.")

    def view_tasks(self):

        if not self.tasks:
            print("No tasks found.")
            return

        print("\n------ TASK LIST ------")

        for index, task in enumerate(self.tasks, start=1):

            status = "✔" if task.completed else "✘"

            print(f"{index}. {task.title} [{status}]")

    def complete_task(self, index):

        if 0 <= index < len(self.tasks):

            self.tasks[index].mark_completed()

            self.storage.save(self.tasks)

            print("Task completed.")

        else:

            print("Invalid task number.")

    def delete_task(self, index):

        if 0 <= index < len(self.tasks):

            deleted = self.tasks.pop(index)

            self.storage.save(self.tasks)

            print(f'"{deleted.title}" deleted.')

        else:

            print("Invalid task number.")