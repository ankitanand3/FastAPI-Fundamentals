from typing import List
from fastapi import APIRouter
from app.models.tasks import TaskResponse, TaskCreate
from app.services import tasks as Services

router = APIRouter()

@router.get('/')
def welcome():
    return {'message': f'Welcome to FastAPI HW'}    

@router.get('/tasks', response_model=List[TaskResponse])
def get_all_tasks():
    return Services.get_all()


@router.get('/tasks/{task_id}')
def get_task_by_task_id(task_id: int):
    return Services.get_by_id(task_id)  


@router.post('/tasks')
def add_task(task: TaskCreate):
    return Services.add(task)   


@router.put('/tasks/{task_id}')
def update_task(task_id: int, task: TaskCreate):
    return Services.update(task_id, task)


@router.delete('/tasks/{task_id}')
def delete_task(task_id: int):
    return Services.delete(task_id)



@router.get('/tasks/completed')                           
def get_completed_tasks():
    return Services.get_completed()