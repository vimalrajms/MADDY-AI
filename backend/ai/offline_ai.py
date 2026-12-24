from difflib import SequenceMatcher


def normalize_text(text):
    return " ".join(str(text).lower().strip().split())


def similarity(first, second):
    return SequenceMatcher(None, first, second).ratio()


def get_last_user_message(context):
    if not isinstance(context, list):
        return None

    for item in reversed(context):
        if item.get("role") == "user":
            return item.get("message")

    return None


def generate_offline_response(message, context=None, language="unknown"):

    if not isinstance(message, str):
        return None

    text = normalize_text(message)

    if not text:
        return None

    # Identity
    if any(word in text for word in [
        "your name", "un name", "உன் பெயர்"
    ]):
        return "En name MADDY!"

    # Greeting
    greetings = [
        "hi", "hello", "vanakkam",
        "வணக்கம்", "ஹாய்"
    ]

    if text in greetings:
        if language == "tamil":
            return "வணக்கம்! நான் MADDY. எப்படி உதவ வேண்டும்?"
        return "Vanakkam! Naan MADDY. Enna help venum?"

    # How are you?
    if text in [
        "how are you",
        "nee epdi irukka",
        "nee eppadi irukka",
        "நீ எப்படி இருக்கிறாய்"
    ]:
        if language == "tamil":
            return "நான் நன்றாக இருக்கிறேன்! நீங்கள் எப்படி இருக்கிறீர்கள்?"
        return "Naan nalla irukken! Nee eppadi irukka?"

    # Context follow-up
    previous = get_last_user_message(context)

    if previous and text in ["why", "yen", "edhuku"]:
        return (
            "Nee munnaadi ketta kelviyoda context "
            "enakku irukku. Konjam detail-ah kelu."
        )

    # Language fallback
    if language == "tamil":
        return "உங்கள் கேள்வியை இன்னும் கொஞ்சம் தெளிவாகச் சொல்ல முடியுமா?"

    if language in ["tanglish", "mixed"]:
        return "Un kelvi enakku innum puriyala. Konjam detail-ah sollu."

    return "I am not confident about the meaning yet. Could you explain it differently?"