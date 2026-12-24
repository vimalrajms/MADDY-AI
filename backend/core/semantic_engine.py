import re
from difflib import SequenceMatcher


INTENT_PATTERNS = {
    "how_are_you": [
        "how are you",
        "how are you doing",
        "how are things",
        "nee eppadi irukka",
        "nee epdi irukka",
        "eppadi irukka",
        "epdi irukka",
        "நீ எப்படி இருக்கிறாய்",
        "நீ எப்படி இருக்க",
        "நலமாக இருக்கிறாயா"
    ],

    "identity": [
        "who are you",
        "what is your name",
        "your name",
        "un name",
        "nee yaaru",
        "nee yaar",
        "உன் பெயர் என்ன",
        "நீ யார்",
        "உன்னுடைய பெயர் என்ன"
    ],

    "conversation": [
        "enna pandra",
        "nee enna pandra",
        "enna panra",
        "nee enna panra",
        "what are you doing",
        "what are you up to",
        "என்ன செய்கிறாய்",
        "என்ன பண்ற",
        "நீ என்ன செய்கிறாய்"
    ],

    "help": [
        "help",
        "help me",
        "i need help",
        "can you help me",
        "enakku help venum",
        "enakku udhavi venum",
        "உதவி வேண்டும்",
        "எனக்கு உதவி வேண்டும்",
        "எனக்கு உதவி தேவை"
    ],

    "greeting": [
        "hi",
        "hello",
        "hey",
        "vanakkam",
        "வணக்கம்",
        "வணக்கம் நண்பா",
        "காலை வணக்கம்",
        "மாலை வணக்கம்"
    ],

    "farewell": [
        "bye",
        "goodbye",
        "see you",
        "poitu varen",
        "போய் வருகிறேன்",
        "பிறகு சந்திப்போம்"
    ]
}


def normalize_text(message):

    text = str(message).lower().strip()

    text = re.sub(r"[?.!,;:]+", "", text)

    text = re.sub(r"\s+", " ", text)

    return text


def similarity(first, second):

    return SequenceMatcher(
        None,
        first,
        second
    ).ratio()


def contains_phrase(text, pattern):

    if re.search(r"[a-zA-Z]", pattern):

        return bool(
            re.search(
                r"(?<![a-zA-Z])"
                + re.escape(pattern)
                + r"(?![a-zA-Z])",
                text
            )
        )

    return pattern in text


def understand_intent(message):

    if not isinstance(message, str) or not message.strip():

        return {
            "intent": "empty",
            "confidence": 1.0,
            "matched_pattern": None
        }

    text = normalize_text(message)

    # Step 1: Exact match
    for intent, patterns in INTENT_PATTERNS.items():

        for pattern in patterns:

            if text == pattern:

                return {
                    "intent": intent,
                    "confidence": 1.0,
                    "matched_pattern": pattern
                }

    # Step 2: Phrase match
    # Longest patterns are checked first.
    all_patterns = []

    for intent, patterns in INTENT_PATTERNS.items():

        for pattern in patterns:

            all_patterns.append((intent, pattern))

    all_patterns.sort(
        key=lambda item: len(item[1]),
        reverse=True
    )

    for intent, pattern in all_patterns:

        if contains_phrase(text, pattern):

            return {
                "intent": intent,
                "confidence": 0.95,
                "matched_pattern": pattern
            }

    # Step 3: Safe fuzzy match
    best_match = None
    best_score = 0.0

    for intent, patterns in INTENT_PATTERNS.items():

        for pattern in patterns:

            score = similarity(text, pattern)

            if score > best_score:

                best_score = score

                best_match = (intent, pattern)

    if best_match and len(text) >= 8 and best_score >= 0.92:

        return {
            "intent": best_match[0],
            "confidence": round(best_score, 2),
            "matched_pattern": best_match[1]
        }

    # Step 4: Unknown
    return {
        "intent": "unknown",
        "confidence": 0.0,
        "matched_pattern": None
    }