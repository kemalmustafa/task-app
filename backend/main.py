from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tüm domainlerden izin verir, istersen frontend URL’sini yazabilirsin
    allow_methods=["*"],  # GET, POST, PUT, DELETE, OPTIONS vs
    allow_headers=["*"],  # tüm header’lara izin verir
)
tasks = []

class Task(BaseModel):
    id: int
    title: str
    completed: bool = False

# CREATE
@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task)
    return task

# READ ALL
@app.get("/tasks")
def get_tasks():
    return tasks

# READ ONE
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task bulunamadı")

# UPDATE
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    for index, task in enumerate(tasks):
        if task.id == task_id:
            tasks[index] = updated_task
            return updated_task
    raise HTTPException(status_code=404, detail="Task bulunamadı")

# DELETE
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    global tasks
    tasks = [t for t in tasks if t.id != task_id]
    return {"message": "Silindi"}

    