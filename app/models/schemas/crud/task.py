from sqlalchemy.orm import Session
from app.models.task import Task

def create_task(db: Session, task, user_id: int):
    db_task = Task(**task.dict(), owner_id=user_id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task
