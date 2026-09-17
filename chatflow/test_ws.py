import asyncio
import websockets
import json

async def test():
    uri = "ws://127.0.0.1:8000/ws/chat/4/"

    async with websockets.connect(uri) as websocket:
        await websocket.send(
            json.dumps({
                "message": "Hello websocket!"
            })
        )

        response = await websocket.recv()
        print(response)

asyncio.run(test())
