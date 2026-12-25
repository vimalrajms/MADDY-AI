from fastapi import WebSocket
from typing import Optional
import asyncio
import json


class WebSocketManager:

    def __init__(self):
        self.robot: Optional[WebSocket] = None
        self.lock = asyncio.Lock()

    async def connect_robot(self, websocket: WebSocket):
        await websocket.accept()

        async with self.lock:
            if self.robot is not None:
                try:
                    await self.robot.close()
                except Exception:
                    pass

            self.robot = websocket

    async def disconnect_robot(self, websocket: WebSocket):
        async with self.lock:
            if self.robot is websocket:
                self.robot = None

    def is_robot_connected(self):
        return self.robot is not None

    async def send_to_robot(self, data: dict):
        if self.robot is None:
            return False

        try:
            await self.robot.send_text(json.dumps(data))
            return True
        except Exception:
            self.robot = None
            return False


websocket_manager = WebSocketManager()