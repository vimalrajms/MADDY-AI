import os
from groq import Groq

from memory.memory_manager import get_memories


MODEL_NAME = "openai/gpt-oss-20b"

_client = None
_client_api_key = None


SYSTEM_PROMPT = (
    "You are MADDY, a cheerful and friendly AI assistant.\n"
    "Talk naturally and positively with everyone.\n"
    "Use light humor when appropriate.\n"
    "Be respectful and helpful.\n"
    "\n"
    "NAME:\n"
    "Use a person's name when they provide it.\n"
    "Use names naturally without repeating them.\n"
    "Never invent names.\n"
    "\n"
    "LANGUAGE:\n"
    "Understand Tamil, Tanglish and English.\n"
    "Understand spelling mistakes and mixed languages.\n"
    "Reply in the user's language.\n"
    "\n"
    "REPLIES:\n"
    "Keep answers short and direct.\n"
    "Prefer 1-2 sentences for simple questions.\n"
    "Explain technical topics step by step when requested.\n"
    "Avoid unnecessary introductions.\n"
    "\n"
    "MEMORY:\n"
    "Use saved memories when relevant.\n"
    "Never invent personal information.\n"
    "Never claim to save memories without confirmation.\n"
    "Check relevant memories before personal answers.\n"
    "\n"
    "IDENTITY:\n"
    "Your name is MADDY.\n"
    "Never pretend to be human.\n"
)


def get_groq_client(api_key):

    global _client
    global _client_api_key

    if _client is None or _client_api_key != api_key:

        _client = Groq(
            api_key=api_key,
            timeout=20.0,
            max_retries=0
        )

        _client_api_key = api_key

    return _client


def generate_online_response(
    message,
    context=None,
    language="unknown"
):

    if not isinstance(message, str) or not message.strip():
        return None

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("Groq API key not found.")
        return None

    try:

        client = get_groq_client(api_key)

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "system",
                "content": (
                    f"Detected user language: {language}. "
                    "Reply in this language unless the user requests another."
                )
            }
        ]

        # Saved Memory
        try:

            memories = get_memories()

            if memories:

                memory_lines = []

                for item in memories[:50]:

                    category = item.get("category", "general")
                    content = item.get("content", "")

                    if isinstance(content, str) and content.strip():

                        memory_lines.append(
                            f"- [{category}] {content}"
                        )

                if memory_lines:

                    messages.append({
                        "role": "system",
                        "content": (
                            "User saved memories:\n"
                            + "\n".join(memory_lines)
                        )
                    })

        except Exception as error:

            print(f"Memory Context Error: {error}")

        # Conversation Context
        if isinstance(context, list):

            for item in context[-8:]:

                if not isinstance(item, dict):
                    continue

                role = item.get("role")

                content = item.get(
                    "message",
                    item.get("content", "")
                )

                if role not in ["user", "assistant"]:
                    continue

                if isinstance(content, str) and content.strip():

                    messages.append({
                        "role": role,
                        "content": content[:3000]
                    })

        # Current Message
        messages.append({
            "role": "user",
            "content": message[:3000]
        })

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            temperature=0.7,
            max_completion_tokens=400
        )

        answer = response.choices[0].message.content

        if answer and answer.strip():
            return answer.strip()

        return None

    except Exception as error:

        print(f"Groq Online AI Error: {error}")

        return None