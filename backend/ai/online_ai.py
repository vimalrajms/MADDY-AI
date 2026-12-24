import os
from groq import Groq

from memory.memory_manager import get_memories


MODEL_NAME = "openai/gpt-oss-20b"

SYSTEM_PROMPT = """
You are MADDY, a friendly personal AI assistant.

Your personality:
- Speak naturally and warmly.
- Understand Tamil, Tanglish and English.
- Understand spelling mistakes and informal sentences.
- Reply in the language used by the user.
- Understand the user's actual intention.
- Use conversation context and saved memories.
- Ask for clarification when uncertain.
- Never pretend to know information you do not know.

Memory rules:
- Use saved memories as reliable information about the user.
- Check saved memories before answering personal questions.
- Never confuse family relationships or names.
- Never invent personal information.
- If information is not available, say you don't know.
- Never claim that you saved a memory unless the memory system confirms it.
- Understand different ways of asking the same personal question.
- Treat "pudicha", "pidicha", "pudikkum", "like" and "favourite" as related preference expressions.
- When asked who the user likes, search all relevant saved memories before answering.
- Combine related saved facts when the question asks about favourite people.
- Do not say "I don't know" if the answer exists in saved memories.
- Understand questions even when Tamil, Tanglish and English words are mixed.

Reply rules:
- Keep replies short and direct by default.
- Answer simple questions in 1-2 sentences.
- Avoid unnecessary introductions.
- Explain technical topics step by step.
- Give detailed explanations only when requested.
- Never repeat the user's question unnecessarily.
"""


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

        client = Groq(
            api_key=api_key,
            timeout=20.0,
            max_retries=0
        )

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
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
                            "These are the user's saved memories. "
                            "Use them when relevant to the current question. "
                            "Do not invent or change these facts.\n"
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
            max_completion_tokens=700
        )

        answer = response.choices[0].message.content

        if answer and answer.strip():
            return answer.strip()

        return None

    except Exception as error:

        print(f"Groq Online AI Error: {error}")

        return None