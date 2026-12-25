from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from services.websocket_manager import websocket_manager

devices_router = APIRouter(prefix="/api/devices", tags=["Devices"])


@devices_router.get("/status")
async def device_status():
    return {
        "device": "MADDY",
        "connected": websocket_manager.is_robot_connected(),
        "status": (
            "connected"
            if websocket_manager.is_robot_connected()
            else "disconnected"
        )
    }


@devices_router.websocket("/robot")
async def robot_websocket(websocket: WebSocket):

    await websocket_manager.connect_robot(websocket)

    try:
        while True:
            message = await websocket.receive_text()

            await websocket.send_json({
                "type": "ack",
                "message": "MADDY backend received data"
            })

    except WebSocketDisconnect:
        await websocket_manager.disconnect_robot(websocket)

    except Exception:
        await websocket_manager.disconnect_robot(websocket)