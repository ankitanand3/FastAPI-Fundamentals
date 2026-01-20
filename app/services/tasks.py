from app.storage import tasks as storage

def add(task):
    return storage.add(task)

def get_all():
    return storage.get_all()

def get_by_id(task_id):
    return storage.get_by_id(task_id)


def update(task_id, task):
    return storage.update(task_id, task)

def delete(task_id):
    return storage.delete(task_id)

def get_completed():
    completed = [task for task in storage.tasks_dictionary.values() if task.status]
    return completed