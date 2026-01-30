from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from datetime import datetime
from app.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    title = Column(String(200))
    description = Column(String(500))
    priority = Column(String(20))
    deadline = Column(DateTime)
    owner_id = Column(Integer, ForeignKey("users.id"))
