# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
# from app.database import get_db
# from app.models.schemas.task import TaskCreate,TaskResponse
# from app.models.schemas.task import TaskCreate
# from app.models.schemas.crud.routers.core.security import get_current_user

# router = APIRouter(prefix="/tasks", tags=["Tasks"])


# from fastapi import APIRouter, Depends, HTTPException, status
# from sqlalchemy.orm import Session
# from typing import List

# from app.database import get_db  # your database session
# from app.models.task import Task  # your SQLAlchemy Task model
# from app.models.schemas.task import TaskCreate, TaskResponse  # updated schemas

# router = APIRouter(
#     prefix="/tasks",
#     tags=["Tasks"]
# )

# # CREATE a new task
# @router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
# def create_task(task: TaskCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
#     new_task = Task(
#         title=task.title,
#         description=task.description,
#         priority=task.priority,
#         deadline=task.deadline,
#         owner_id=current_user.id  # link task to logged-in user
#     )
#     db.add(new_task)
#     db.commit()
#     db.refresh(new_task)
#     return new_task

# # GET all tasks
# @router.get("/", response_model=List[TaskResponse])
# def get_tasks(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
#     tasks = db.query(Task).filter(Task.owner_id == current_user.id).all()
#     return tasks

# # GET single task by ID
# @router.get("/{task_id}", response_model=TaskResponse)
# def get_task(task_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
#     task = db.query(Task).filter(Task.id == task_id, Task.owner_id == current_user.id).first()
#     if not task:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
#     return task

# # UPDATE a task
# @router.put("/{task_id}", response_model=TaskResponse)
# def update_task(task_id: int, updated_task: TaskCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
#     task = db.query(Task).filter(Task.id == task_id, Task.owner_id == current_user.id).first()
#     if not task:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    
#     task.title = updated_task.title
#     task.description = updated_task.description
#     task.priority = updated_task.priority
#     task.deadline = updated_task.deadline

#     db.commit()
#     db.refresh(task)
#     return task

# # DELETE a task
# @router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_task(task_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
#     task = db.query(Task).filter(Task.id == task_id, Task.owner_id == current_user.id).first()
#     if not task:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    
#     db.delete(task)
#     db.commit()
#     return {"detail": "Task deleted successfully"}





from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.task import Task
from app.models.schemas.task import TaskCreate, TaskResponse
from app.models.schemas.crud.routers.core.security import get_current_user

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

# CREATE a new task
@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    new_task = Task(
        title=task.title,
        description=task.description,
        priority=task.priority,
        deadline=task.deadline,
        owner_id=current_user.id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


# GET all tasks
@router.get("/", response_model=List[TaskResponse])
def get_tasks(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return db.query(Task).filter(Task.owner_id == current_user.id).all()


# GET single task by ID
@router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.owner_id == current_user.id
    ).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


# UPDATE a task
@router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    updated_task: TaskCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.owner_id == current_user.id
    ).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    task.title = updated_task.title
    task.description = updated_task.description
    task.priority = updated_task.priority
    task.deadline = updated_task.deadline

    db.commit()
    db.refresh(task)
    return task


# DELETE a task
@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.owner_id == current_user.id
    ).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()


