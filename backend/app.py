from pathlib import Path
from datetime import datetime, timezone
from fastapi.middleware.cors import CORSMiddleware
from api.voice import router as voice_router
from api.devices import devices_router
from api.control import control_router


from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from database.connection import initialize_database
from database.conversation_history import (
    save_message,
    get_history,
    clear_history
)

from core.conversation_engine import generate_reply
from ai.ai_provider import get_response_mode

from memory.memory_manager import (
    get_memories,
    search_memory,
    delete_memory
)

from memory.memory_confirmation import (
    request_memory,
    confirm_memory,
    cancel_memory
)


# DATABASE INITIALIZATION
initialize_database()


# FASTAPI APPLICATION
# FASTAPI APPLICATION
app = FastAPI(
    title="MADDY API",
    description="MADDY Robot and Assistant Backend",
    version="1.1.0"
)

# CORS CONFIGURATION
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "https://maddy-ai-kappa.vercel.app"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

# MADDY VOICE API
# MADDY VOICE API
app.include_router(voice_router)

# MADDY ROBOT API
app.include_router(devices_router)
app.include_router(control_router)

# SINGLE-USER LOCAL PROTOTYPE SESSION
SESSION_ID = "local-user"


# REQUEST MODELS
class MessageRequest(BaseModel):
    message: str = Field(min_length=1, max_length=3000)


class MemorySaveRequest(BaseModel):
    session_id: str
    category: str = Field(min_length=1, max_length=50)
    content: str = Field(min_length=1, max_length=1000)


class MemorySessionRequest(BaseModel):
    session_id: str


# HOME API
@app.get("/api")
def api_home():
    return {
        "name": "MADDY",
        "message": "Backend is running",
        "version": "1.1.0"
    }


# HEALTH CHECK
@app.get("/api/health")
def health():
    return {
        "mode": "hybrid",
        "robot": "MADDY",
        "backend": "running",
        "time": datetime.now(timezone.utc).isoformat()
    }


# ASSISTANT CHAT
@app.post("/api/assistant/message")
def assistant_message(request: MessageRequest):

    message = request.message.strip()

    if not message:
        return {
            "success": False,
            "message": "Message cannot be empty."
        }

    save_message("user", message)

    reply = generate_reply(
        message,
        session_id=SESSION_ID
    )

    save_message("assistant", reply)

    return {
        "success": True,
        "robot": "MADDY",
        "mode": get_response_mode(),
        "user_message": message,
        "reply": reply
    }


# CHAT HISTORY
@app.get("/api/chat/history")
def chat_history():
    return {
        "success": True,
        "history": get_history()
    }


@app.delete("/api/chat/history")
def delete_chat_history():
    clear_history()

    return {
        "success": True,
        "message": "Conversation history cleared."
    }


# READ ALL MEMORIES
@app.get("/api/memory")
def read_memories():
    memories = get_memories()

    return {
        "success": True,
        "memories": memories
    }


# REQUEST MEMORY CONFIRMATION
@app.post("/api/memory/request")
def memory_request(request: MemorySaveRequest):
    return request_memory(
        request.session_id,
        request.category,
        request.content
    )


# CONFIRM MEMORY
@app.post("/api/memory/confirm")
def memory_confirm(request: MemorySessionRequest):
    return confirm_memory(request.session_id)


# CANCEL MEMORY
@app.post("/api/memory/cancel")
def memory_cancel(request: MemorySessionRequest):
    return cancel_memory(request.session_id)


# SEARCH MEMORY
@app.get("/api/memory/search")
def memory_search(keyword: str):
    return {
        "success": True,
        "results": search_memory(keyword)
    }


# DELETE MEMORY
@app.delete("/api/memory/{memory_id}")
def memory_remove(memory_id: int):
    deleted = delete_memory(memory_id)

    return {
        "success": deleted,
        "message": (
            "Memory deleted."
            if deleted
            else "Memory not found."
        )
    }


# SERVE EXISTING WEBSITE
WEB_DIR = Path(__file__).resolve().parent.parent / "web"

app.mount(
    "/",
    StaticFiles(directory=str(WEB_DIR), html=True),
    name="website"
)