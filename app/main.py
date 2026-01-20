from fastapi import FastAPI, APIRouter
from app.routes.tasks import router

app = FastAPI()

app.include_router(router)