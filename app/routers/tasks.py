from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException, status

from app.models import Task, TaskCreate, TaskUpdate
from app.storage import InMemoryTaskStore, get_store

router = APIRouter(prefix="/tasks", tags=["tasks"])

StoreDep = Annotated[InMemoryTaskStore, Depends(get_store)]


@router.get("", response_model=list[Task])
def list_tasks(store: StoreDep) -> list[Task]:
    return store.list()


@router.post("", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, store: StoreDep) -> Task:
    return store.create(payload)


@router.get("/count")
def count_tasks(store: StoreDep) -> dict[str, int]:
    return {"count": len(store.list())}


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int, store: StoreDep) -> Task:
    task = store.get(task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@router.put("/{task_id}", response_model=Task)
def replace_task(task_id: int, payload: TaskCreate, store: StoreDep) -> Task:
    task = store.replace(task_id, payload)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@router.patch("/{task_id}", response_model=Task)
def update_task(task_id: int, payload: TaskUpdate, store: StoreDep) -> Task:
    task = store.update(task_id, payload)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, store: StoreDep) -> None:
    if not store.delete(task_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
