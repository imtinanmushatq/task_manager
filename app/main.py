from fastapi import FastAPI
from app.models.schemas.crud.routers import auth
from app.models.schemas.crud.routers import task
from app.database import Base, engine
from app.models.schemas.crud.routers.core.websocket.ws import router as websocket_router


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Manager API")

app.include_router(auth.router)
app.include_router(task.router)
app.include_router(websocket_router)  # ✅ Correct
