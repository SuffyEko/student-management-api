from fastapi import FastAPI
from contextlib import asynccontextmanager

from .routers.students import router
from app.database import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(router)



@app.get("/")
def home():
    return {"message": "My API is running"}


@app.get("/about")
def about():
    return {
        "name": "student-management-api",
        "purpose": "Manage student records",
        "version": "1.0.0"
    }


