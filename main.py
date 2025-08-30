from fastapi import FastAPI, HTTPException

from models import Task, TaskWithID
from operations import read_all_tasks, read_task_by_id, create_task, modify_task, remove_task



app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/tasks", response_model=list[TaskWithID])
def get_tasks():
    tasks = read_all_tasks()
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    task = read_task_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.post("/tasks", response_model=TaskWithID)
def add_task(task: Task):
    new_task = create_task(task)
    return new_task

@app.put("/tasks/{task_id}", response_model=TaskWithID)
def update_task(task_id: int, task: dict):
    updated_task = modify_task(task_id, task)
    if updated_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated_task

@app.delete("/task/{task_id}", response_model=Task)
def delete_task(task_id: int):
    removed_task = remove_task(task_id)
    if removed_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return removed_task

