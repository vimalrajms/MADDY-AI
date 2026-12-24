from ai.online_ai import generate_online_response
from ai.offline_ai import generate_offline_response
from core.context_manager import build_context


_last_response_mode = "local"


def reset_response_mode():
    global _last_response_mode
    _last_response_mode = "local"


def get_response_mode():
    return _last_response_mode


def generate_ai_response(message, context=None, language="unknown"):

    global _last_response_mode

    if not isinstance(message, str) or not message.strip():
        return "Konjam clear-ah sollu. Un message puriyala."

    if context is None:
        context = build_context()

    # Online AI
    try:
        response = generate_online_response(
            message=message,
            context=context,
            language=language
        )

        if response:
            _last_response_mode = "online"
            return response

    except Exception as error:
        print(f"Online AI Error: {error}")

    # Offline fallback
    try:
        response = generate_offline_response(
            message=message,
            context=context,
            language=language
        )

        if response:
            _last_response_mode = "offline"
            return response

    except Exception as error:
        print(f"Offline AI Error: {error}")

    return None