# from pydantic import BaseModel
# from datetime import datetime

# class TaskCreate(BaseModel):
#     title: str
#     description: str
#     priority: str
#     deadline: datetime

# class TaskResponse(TaskCreate):
#     id: int

#     class Config:
#         from_attributes = True


from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Schema for creating a task
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: Optional[str] = "low"
    deadline: Optional[datetime] = None

# Schema for reading / responding with a task
class TaskResponse(TaskCreate):
    id: int
    owner_id: int  # include owner_id if you want to track owner

    class Config:
        orm_mode = True  # <-- fixed


