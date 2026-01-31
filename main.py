from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="Task Manager API")

class Task(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: Optional[datetime] = None

tasks_db = []
task_id_counter = 1

@app.get("/")
def home():
    return {"message": "Welcome to Task Manager API!"}

@app.get("/tasks")
def get_tasks():
    return tasks_db

@app.post("/tasks")
def create_task(task: Task):
    global task_id_counter
    new_task = {
        "id": task_id_counter,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
        "created_at": datetime.now()
    }
    tasks_db.append(new_task)
    task_id_counter += 1
    return new_task