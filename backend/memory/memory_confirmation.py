from memory.memory_manager import save_memory


pending_memories = {}


def request_memory(session_id, category, content):

    if not isinstance(content, str):
        return {
            "success": False,
            "message": "Memory content must be text."
        }

    content = content.strip()

    if not content:
        return {
            "success": False,
            "message": "Memory content cannot be empty."
        }

    if session_id in pending_memories:
        return {
            "success": False,
            "message": (
                "Already one memory is waiting for confirmation. "
                "Please confirm or cancel it first."
            )
        }

    pending_memories[session_id] = {
        "category": category,
        "content": content
    }

    return {
        "success": True,
        "confirmation_required": True,
        "message": (
            "Indha information-ai nabakam vechchikava?"
        )
    }


def has_pending_memory(session_id):
    return session_id in pending_memories


def get_pending_memory(session_id):
    pending = pending_memories.get(session_id)

    if not pending:
        return None

    return {
        "category": pending["category"],
        "content": pending["content"]
    }


def confirm_memory(session_id):

    pending = pending_memories.get(session_id)

    if not pending:
        return {
            "success": False,
            "message": "Pending memory not found."
        }

    result = save_memory(
        category=pending["category"],
        content=pending["content"],
        confirmed=True
    )

    if result.get("success"):
        del pending_memories[session_id]

        return {
            "success": True,
            "message": (
                "Seri! Indha information-ai nabakam vechchikitten."
            ),
            "memory_id": result.get("memory_id")
        }

    return {
        "success": False,
        "message": result.get(
            "message",
            "Memory save aagala. Marubadi try pannalam."
        )
    }


def cancel_memory(session_id):

    if session_id not in pending_memories:
        return {
            "success": False,
            "message": "Pending memory not found."
        }

    del pending_memories[session_id]

    return {
        "success": True,
        "message": "Seri! Memory save cancel pannitten."
    }