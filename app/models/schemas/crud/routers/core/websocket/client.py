import asyncio
import websockets

async def connect():
    url = "ws://localhost:8000/ws/tasks"  # Your server URL
    async with websockets.connect(url) as websocket:
        # Send a message to the server
        await websocket.send('{"task": "Complete client code"}')
        print("Message sent!")

        # Receive message from server
        response = await websocket.recv()
        print("Server says:", response)

asyncio.run(connect())
