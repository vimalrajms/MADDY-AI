import re

from memory.memory_confirmation import request_memory


TEACHING_TRIGGERS = [
    "maddy learn",
    "maddy kathukko",
    "maddy kaththukko",
    "i want to teach you",
    "let me teach you",
    "remember this lesson",
    "learn this",
    "naan unakku solli tharen",
    "naan unakku kaththu tharen",
    "idha kathukko",
    "இதைக் கற்றுக்கொள்",
    "நான் உனக்கு கற்றுத் தருகிறேன்"
]


BEHAVIOUR_TRIGGERS = [
    "from now on",
    "ini nee",
    "inime nee",
    "un behaviour",
    "nee eppovum",
    "இனிமேல் நீ"
]


def normalize_text(text):
    if not isinstance(text, str):
        return ""

    return " ".join(text.lower().strip().split())


def detect_teaching_request(message):
    text = normalize_text(message)

    return any(
        trigger in text
        for trigger in TEACHING_TRIGGERS
    )


def detect_teaching_category(message):
    text = normalize_text(message)

    if any(
        trigger in text
        for trigger in BEHAVIOUR_TRIGGERS
    ):
        return "teaching_behaviour"

    return "teaching_knowledge"


def clean_teaching_content(content):
    if not content:
        return None

    content = content.strip()

    content = re.sub(
        r"^(this|that|idhu|ithu)\s*:\s*",
        "",
        content,
        flags=re.IGNORECASE
    )

    content = content.strip(" ,.!:-\n\t")

    if not content:
        return None

    if content.lower() in ["?", "??", "none", "null"]:
        return None

    return content


def extract_teaching_content(message):
    if not isinstance(message, str):
        return None

    original = message.strip()
    lowered = original.lower()

    sorted_triggers = sorted(
        TEACHING_TRIGGERS,
        key=len,
        reverse=True
    )

    for trigger in sorted_triggers:

        index = lowered.find(trigger)

        if index == -1:
            continue

        content = original[index + len(trigger):]

        content = clean_teaching_content(content)

        return content

    return None


def prepare_teaching(session_id, message):

    if not detect_teaching_request(message):
        return {
            "success": False,
            "message": "Teaching request identify pannala."
        }

    content = extract_teaching_content(message)

    if not content:
        return {
            "success": False,
            "needs_clarification": True,
            "message": (
                "Enakku enna kaththu kodukka pora? "
                "Konjam detail-ah sollu."
            )
        }

    category = detect_teaching_category(content)

    result = request_memory(
        session_id=session_id,
        category=category,
        content=content
    )

    if not result.get("success"):
        return result

    return {
        "success": True,
        "confirmation_required": True,
        "category": category,
        "content": content,
        "message": (
            "Naan purinjukittadhu:\n\n"
            + content
            + "\n\n"
            + "Idhudhaan nee enakku kaththu koduthadhaa?\n"
            + "Seri-na Aama sollu. "
            + "Thappu-na Illa solli correct pannalaam."
        )
    }