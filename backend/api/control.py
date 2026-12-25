from fastapi import APIRouter
from pydantic import BaseModel

from control.robot_controller import (
    get_robot_status,
    send_robot_command
)

control_router = APIRouter(prefix="/api/robot", tags=["Robot Control"])


class RobotCommand(BaseModel):
    command: str


@control_router.get("/status")
async def robot_status():
    return await get_robot_status()


@control_router.post("/command")
async def robot_command(data: RobotCommand):
    return await send_robot_command(data.command)