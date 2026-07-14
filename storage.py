# storage.py

import json
import os
from task import Task


class BaseStorage:
    def save(self, tasks):
        pass

    def load(self):
        pass


class Storage(BaseStorage):

    def __init__(self, filename="tasks.json"):
        self.filename = filename

    def save(self, tasks):

        data = [task.to_dict() for task in tasks]

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def load(self):

        if not os.path.exists(self.filename):
            return []

        with open(self.filename, "r") as file:
            data = json.load(file)

        return [Task.from_dict(task) for task in data]