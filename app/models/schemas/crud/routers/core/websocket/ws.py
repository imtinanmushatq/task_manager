from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from fastapi import FastAPI, WebSocket

router = APIRouter()

active_connections = []

@router.websocket("/ws/tasks")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    active_connections.append(websocket)

    try:
        while True:
            data = await websocket.receive_text()
            print("Message:", data)

            for connection in active_connections:
                await connection.send_text(data)

    except WebSocketDisconnect:
        active_connections.remove(websocket)
        print("Client disconnected")







app = FastAPI()

@app.websocket("/ws/tasks")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        print(f"Message: {data}")
        await websocket.send_text(f"Server received: {data}")  # <-- echo back

