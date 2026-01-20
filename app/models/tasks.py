from pydantic import BaseModel

class TaskCreate(BaseModel):
    details: str
    status: bool = False

class TaskResponse(TaskCreate):
    id: int
