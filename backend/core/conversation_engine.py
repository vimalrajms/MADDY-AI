from datetime import datetime
import re
from ai.ai_provider import (
    generate_ai_response,
    reset_response_mode,
    get_response_mode
)

from core.language_engine import detect_language
from core.understanding_engine import understand_message
from core.context_manager import (
    get_recent_context,
    get_last_user_message,
    get_last_assistant_reply
)
from core.normal_conversation import get_conversation_reply

from learning.teaching_engine import (
    detect_teaching_request,
    prepare_teaching
)

from memory.memory_manager import get_memories
from memory.memory_confirmation import (
    request_memory,
    confirm_memory,
    cancel_memory,
    has_pending_memory
)


DEFAULT_SESSION = "local-user"


def normalize(text):
    return " ".join(str(text).lower().strip().split())


def extract_memory_content(message):

    commands = [
        "nabakam vechchiko",
        "nabakam vachiko",
        "nabakam vechchikanum",
        "remember that",
        "remember this",
        "நினைவில் வைத்துக்கொள்",
        "ஞாபகம் வைத்துக்கோ"
    ]

    original = message.strip()
    lowered = original.lower()

    for command in commands:

        index = lowered.find(command.lower())

        if index != -1:

            before = original[:index].strip()
            after = original[index + len(command):].strip()

            content = (before + " " + after).strip()

            content = content.strip(" ,.!:-")

            return content if content else None

    return None

def language_reply(language, tamil, tanglish, english):

    if language == "tamil":
        return tamil

    if language == "tanglish":
        return tanglish

    return english


def handle_memory_confirmation(text, session_id):

    yes_words = [
        "aama", "ama", "yes", "save it",
        "ஆமாம்", "ஆம்", "சேமி"
    ]

    no_words = [
        "illa", "illai", "no", "cancel",
        "வேண்டாம்", "இல்லை"
    ]

    if text in yes_words:

        result = confirm_memory(session_id)

        return result["message"]

    if text in no_words:

        result = cancel_memory(session_id)

        return result["message"]

    return (
        "Indha information-ai save pannava? "
        "Aama allathu Illa nu sollu."
    )

def handle_memory_recall(text):

    retrieve_words = [
        "what do you remember",
        "what do you know about me",
        "enna nabakam irukku",
        "enna nabakam erukku",
        "enna nyabagam irukku",
        "enna nyabagam erukku",
        "enakku enna theriyum",
        "enna sonnen",
        "naan enna sonnen",
        "show my memories",
        "show memories",
        "my memories",
        "remembered information",

                "enaku pudichavanga",
        "enaku pudichavanga yaru",
        "enaku pudichavanga yaaru",
        "enaku pudichchavaga yaru",
        "enaku pudichchavanga yaru",
        "enakku pudichchavanga yaar",
        "enakku pudichavanga yaar",
        "enakku pidichavanga yaaru",
        "enakku romba pidichavanga yaru",
        "enakku romba pidichavanga yaaru",

        # Favourite people recall
        "enakku pudichchavanga",
        "enakku pudichavanga yaru",
        "enakku pudichchavanga yaaru",
        "enakku pidichavanga yaru",
        "enakku pidichavanga yaaru",
        "enakku yaaru romba pudikkum",
        "enakku yaarai romba pudikkum",
        "enakku enna romba pudikkum",
        "enakku romba pudichchavanga yaru",
        "enakku romba pudichavanga yaaru",
        "enakku pidithavanga yaar",

        "நான் என்ன சொன்னேன்",
        "என்ன நினைவில் இருக்கு",
        "என்ன ஞாபகம் இருக்கு",
        "என்ன ஞாபகம் இருக்கிறது",
        "நினைவில் இருப்பவை",
        "எனக்கு யாரை ரொம்ப பிடிக்கும்",
        "எனக்கு பிடித்தவர்கள் யார்"
    ]

    if not any(word in text for word in retrieve_words):
        return None

    memories = get_memories()

    if not memories:
        return "Innum memories save pannala."

    saved = []

    for item in memories:

        content = str(item.get("content", "")).strip()

        content = re.sub(
            r"^(this|that|idhu|ithu)\s*:\s*",
            "",
            content,
            flags=re.IGNORECASE
        )

        if not content:
            continue

        if content.lower() in [
            "?",
            "??",
            "none",
            "null",
            "-"
        ]:
            continue

        saved.append(content)

        if len(saved) >= 20:
            break

    if not saved:
        return "Innum valid memories save pannala."

    return (
        "Naan nabakam vechchirukkura vishayangal:\n"
        + "\n".join("- " + content for content in saved)
    )
def handle_special_information(text):

    if "vimal oda akka yaru" in text:
        return "Vimal oda akka Vishali."

    

    if any(word in text for word in [
        "time",
        "neram",
        "நேரம்"
    ]):
        return (
            "Ippo time: "
            + datetime.now().strftime("%I:%M %p")
        )

    return None


def handle_intent(intent, language):

    if intent == "greeting":

        return language_reply(
            language,
            "வணக்கம்! எப்படி இருக்கிறீர்கள்?",
            "Vanakkam nanba! Epdi irukka?",
            "Hello! How are you?"
        )

    if intent == "how_are_you":

        return language_reply(
            language,
            "நான் நன்றாக இருக்கிறேன்! நீங்கள் எப்படி இருக்கிறீர்கள்?",
            "Naan nalla irukken! Nee epdi irukka?",
            "I'm doing well! How are you?"
        )

    if intent == "identity":

        return language_reply(
            language,
            "என் பெயர் MADDY!",
            "En name MADDY!",
            "My name is MADDY!"
        )

    if intent == "conversation":

        return language_reply(
            language,
            "உங்களுடன் பேசிக்கொண்டிருக்கிறேன்! நீங்கள் என்ன செய்கிறீர்கள்?",
            "Un kooda pesittu irukken! Nee enna pandra?",
            "I'm chatting with you! What are you doing?"
        )

    if intent == "help":

        return language_reply(
            language,
            "கண்டிப்பாக உதவுகிறேன்! என்ன உதவி வேண்டும்?",
            "Kandippa help panren! Enna help venum?",
            "Of course! What do you need help with?"
        )

    if intent == "farewell":

        return language_reply(
            language,
            "சரி! பிறகு பேசலாம். கவனமாக இருங்கள்!",
            "Seri nanba! Appuram pesalam!",
            "Goodbye! Take care!"
        )

    return None


def handle_context_followup(message, language):

    text = normalize(message)

    last_reply = get_last_assistant_reply()

    if not last_reply:
        return None

    # User answers how they are feeling.

    positive_words = [
        "nalla irukken",
        "nalla iruken",
        "fine",
        "i am fine",
        "i am good",
        "good",
        "நன்றாக இருக்கிறேன்",
        "நல்லா இருக்கேன்",
        "நலமாக இருக்கிறேன்"
    ]

    if any(word in text for word in positive_words):

        if any(word in last_reply.lower() for word in [
            "nee epdi irukka",
            "how are you",
            "நீங்கள் எப்படி"
        ]):

            return language_reply(
                language,
                "அருமை! இன்று என்ன செய்யப் போகிறீர்கள்?",
                "Super nanba! Innaikku enna panna pora?",
                "That's great! What are you planning to do today?"
            )

    negative_words = [
        "not good",
        "i am sad",
        "sad ah irukken",
        "kastama irukku",
        "கஷ்டமாக இருக்கிறது",
        "சோகமாக இருக்கிறேன்"
    ]

    if any(word in text for word in negative_words):

        return language_reply(
            language,
            "என்ன நடந்தது? சொல்ல விரும்பினால் நான் கேட்கிறேன்.",
            "Enna aachu? Solla virumbina sollu.",
            "What's going on? You can tell me if you'd like."
        )

    return None

def generate_reply(message, session_id=DEFAULT_SESSION):

    reset_response_mode()

    text = normalize(message)

    if not text:
        return "Please type something."

    # 1. Pending memory confirmation
    if has_pending_memory(session_id):
        return handle_memory_confirmation(text, session_id)

    # 2. Teaching Engine
    if detect_teaching_request(message):
        result = prepare_teaching(
            session_id=session_id,
            message=message
        )
        return result["message"]

    # 3. Normal memory request
    content = extract_memory_content(message)

    if content is not None:
        if not content:
            return "Enna information-ai nabakam vechchikkanum nu sollu."

        result = request_memory(
            session_id=session_id,
            category="general",
            content=content
        )
        return result["message"]

    # 4. Memory recall
    memory_reply = handle_memory_recall(text)

    if memory_reply:
        return memory_reply

    # 5. Language detection
    language = detect_language(message)

    # 6. NLU
    understanding = understand_message(message)
    intent = understanding["intent"]

    # 7. Special information
    special_reply = handle_special_information(text)

    if special_reply:
        return special_reply

    # 8. Context follow-up
    context_reply = handle_context_followup(message, language)

    if context_reply:
        return context_reply

       # 9. Online AI with Offline Fallback
    ai_reply = generate_ai_response(
        message=message,
        language=language
    )

    if ai_reply:
        return ai_reply

    # 10. Intent response fallback
    intent_reply = handle_intent(intent, language)

    if intent_reply:
        return intent_reply

    # 11. Normal conversation fallback
    conversation_reply = get_conversation_reply(message)

    if conversation_reply:
        return conversation_reply