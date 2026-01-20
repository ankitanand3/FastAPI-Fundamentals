from app.models.tasks import TaskCreate, TaskResponse
tasks_dictionary = {}

def add(task: TaskCreate):
    task_id = len(tasks_dictionary) + 1
    tasks_dictionary[task_id] = TaskResponse(
        id = task_id,
        details = task.details,
        status = task.status
    )
    return tasks_dictionary[task_id]
    

def get_all():
    all_tasks_list = []
    for task in tasks_dictionary.values():
        all_tasks_list.append(task)
    return all_tasks_list

def get_by_id(task_id: int):
    return tasks_dictionary.get(task_id)
    

        

def update(task_id: int, task: TaskCreate):
    tasks_dictionary[task_id] = TaskResponse(
        id = task_id,
        details = task.details,
        status = task.status
    )
    return tasks_dictionary[task_id]

def delete(task_id: int):
    del tasks_dictionary[task_id]
    return {'message': 'task deleted!'}
