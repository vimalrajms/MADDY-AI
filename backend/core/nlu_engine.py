import re
import unicodedata
from difflib import SequenceMatcher


# Common Tanglish variations
WORD_VARIATIONS = {
    "epdi": "eppadi",
    "epd": "eppadi",
    "eppadi": "eppadi",
    "epdiya": "eppadi",

    "iruka": "irukka",
    "irukka": "irukka",
    "irukiya": "irukkiya",
    "irukiya": "irukkiya",

    "ena": "enna",
    "enna": "enna",

    "panra": "pandra",
    "panna": "panna",
    "pandra": "pandra",
    "pannura": "pandra",

    "enaku": "enakku",
    "enakku": "enakku",

    "venum": "venum",
    "vunum": "venum",

    "sollu": "sollu",
    "solu": "sollu",

    "saptiya": "saaptiya",
    "saaptiya": "saaptiya",

    "nan": "naan",
    "naan": "naan",

    "nalaiku": "naalaikku",
    "naalaiku": "naalaikku",

    "theriyala": "theriyala",
    "teriyala": "theriyala",

    "irka": "irukka",
"iruk": "irukku",
"iruku": "irukku",
"irukaa": "irukka",
"kathuka": "kaththukka",
"kathukanum": "kaththukkanum"
}


def clean_text(message):
    if not isinstance(message, str):
        return ""

    import unicodedata

    text = unicodedata.normalize("NFC", message)
    text = text.lower().strip()

    # Preserve Unicode letters, including Tamil.
    cleaned = []

    for char in text:
        category = unicodedata.category(char)

        if category.startswith("L") or category.startswith("M") or category == "N" or char.isspace():
            cleaned.append(char)
        else:
            cleaned.append(" ")

    text = "".join(cleaned)

    # Remove extra spaces
    text = " ".join(text.split())

    return text


def normalize_words(message):
    text = clean_text(message)

    words = text.split()
    normalized_words = []

    for word in words:
        normalized_words.append(
            WORD_VARIATIONS.get(word, word)
        )

    return " ".join(normalized_words)


def similarity(first, second):
    return SequenceMatcher(
        None,
        first,
        second
    ).ratio()


def fuzzy_word_match(word, vocabulary, threshold=0.82):
    if word in vocabulary:
        return word

    matches = []

    for candidate in vocabulary:
        score = similarity(word, candidate)

        if score >= threshold:
            matches.append((score, candidate))

    if not matches:
        return word

    matches.sort(reverse=True)

    return matches[0][1]


def normalize_known_words(message, vocabulary):
    words = normalize_words(message)

    corrected = []

    for word in words.split():
        corrected.append(
            fuzzy_word_match(word, vocabulary)
        )

    return " ".join(corrected)


def understand_text(message):
    if not isinstance(message, str):
        message = ""

    original = message.strip()

    # Preserve Tamil Unicode characters
    normalized = normalize_words(original)

    return {
        "original": original,
        "normalized": normalized,
        "language": detect_message_language(original),
        "has_text": bool(normalized)
    }

def detect_message_language(message):
    tamil = any(
        "\u0B80" <= char <= "\u0BFF"
        for char in message
    )

    english = any(
        "a" <= char.lower() <= "z"
        for char in message
    )

    if tamil and english:
        return "mixed"

    if tamil:
        return "tamil"

    if english:
        tanglish_words = {
            "enna",
            "eppadi",
            "pandra",
            "irukka",
            "venum",
            "sollu",
            "nanba",
            "enakku",
            "naan"
        }

        words = set(normalize_words(message).split())

        if words.intersection(tanglish_words):
            return "tanglish"

        return "english"

    return "unknown"