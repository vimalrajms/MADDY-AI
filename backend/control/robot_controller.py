from services.websocket_manager import websocket_manager


async def get_robot_status():
    return {
        "robot": "MADDY",
        "connected": websocket_manager.is_robot_connected()
    }


async def send_robot_command(command: str):

    allowed_commands = [
        "SMILE",
        "NORMAL",
        "HAPPY",
        "ANGRY",
        "BEAST",
        "COOL",
        "CYBER",
        "SLEEPY",
        "THINKING",
        "WINK",
        "SCAN",
        "SURPRISED",
        "LOVE",
        "SHY",
        "BLUSH",
        "EXCITED",
        "LAUGH",
        "CONFUSED",
        "CURIOUS",
        "PROUD",
        "LISTENING",
        "ALERT"
    ]

    command = command.strip().upper()

    if command not in allowed_commands:
        return {
            "success": False,
            "message": "Invalid robot command"
        }

    sent = await websocket_manager.send_to_robot({
        "type": "expression",
        "command": command
    })

    return {
        "success": sent,
        "command": command,
        "message": "Command sent" if sent else "Robot is not connected"
    }