from database.conversation_history import get_history


DEFAULT_CONTEXT_LIMIT = 10


def get_recent_context(limit=DEFAULT_CONTEXT_LIMIT):

    try:
        history = get_history(limit=limit)

        if not history:
            return []

        if history[-1].get("role") == "user":
            history = history[:-1]

        return history

    except Exception as error:
        print(f"Context Error: {error}")
        return []


def build_context(limit=DEFAULT_CONTEXT_LIMIT):

    history = get_recent_context(limit)

    context = []

    for item in history:
        role = item.get("role")
        message = item.get("message", "")

        if role in ["user", "assistant"] and message:
            context.append({
                "role": role,
                "message": message
            })

    return context


def get_last_user_message():

    history = get_recent_context(20)

    for item in reversed(history):
        if item.get("role") == "user":
            return item.get("message")

    return None


def get_last_assistant_reply():

    history = get_recent_context(20)

    for item in reversed(history):
        if item.get("role") == "assistant":
            return item.get("message")

    return None


def get_last_exchange():

    history = get_recent_context(20)

    last_user = None
    last_assistant = None

    for item in reversed(history):

        role = item.get("role")
        message = item.get("message", "")

        if role == "assistant" and last_assistant is None:
            last_assistant = message

        elif role == "user" and last_user is None:
            last_user = message

        if last_user and last_assistant:
            break

    return {
        "user": last_user,
        "assistant": last_assistant
    }


def get_context_summary(limit=10):

    context = build_context(limit)

    if not context:
        return "No previous conversation."

    summary = []

    for item in context:
        role = item["role"].upper()
        message = item["message"]

        summary.append(f"{role}: {message}")

    return "\n".join(summary)