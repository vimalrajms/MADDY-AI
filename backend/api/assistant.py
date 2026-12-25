from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from core.conversation_engine import generate_reply


router = APIRouter(
    prefix="/api/assistant",
    tags=["MADDY Assistant"]
)


class AssistantMessage(BaseModel):
    message: str = Field(min_length=1, max_length=5000)
    session_id: str = "local-user"


@router.post("/message")
async def assistant_message(data: AssistantMessage):

    try:
        reply = generate_reply(
            message=data.message,
            session_id=data.session_id
        )

        return {
            "success": True,
            "robot": "MADDY",
            "user_message": data.message,
            "reply": reply
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="MADDY AI response failed."
        )