import re
import unicodedata


# --------------------------------------------------
# MADDY LANGUAGE ENGINE
# Tamil + English + Tanglish + Mixed
# --------------------------------------------------


TANGLISH_WORDS = {
    # Basic conversation
    "enna", "ena", "nee", "naan", "nan",
    "neenga", "naanga", "neenga",
    "yaaru", "yaru", "enga", "engae",
    "eppo", "epdi", "epd", "eppadi",
    "yen", "yenn", "edhuku", "ethuku",

    # Greetings
    "vanakkam",
    "nandri",

    # Conversation
    "sollu", "solu", "pesu", "pesunga",
    "pandra", "panra", "pannura",
    "panna", "panre", "panraiya",
    "irukka", "iruka", "irukiya",
    "irukku", "iruku", "iruk",
    "irukaa", "illa", "illaya",
    "aama", "ama", "seri", "sari",
    "apdi", "ipdi", "ippadi",
    "theriyala", "theriyum",
    "puriyala", "puriyuthu",

    # Personal words
    "enakku", "enaku", "unakku", "unaku",
    "unnoda", "ennoda", "namma",
    "nanba", "thambi", "akka", "anna",

    # Common actions
    "venum", "vunum", "vendam",
    "kudu", "kudunga", "pannu",
    "pannunga", "seiya", "sei",
    "saptiya", "saaptiya",
    "padikuren", "padikkanum",
    "kathuka", "kathukanum",
    "paaru", "parunga",

    # Time and feelings
    "nalaiku", "naalaiku", "innaiku",
    "netru", "ippo", "ippa",
    "romba", "konjam", "nalla",
    "pidikkum", "pudikkum",
    "kashtam", "sandhosham",

    # Questions and replies
    "aen", "yenna", "epdiya",
    "eppadiya", "ennaachu",
    "ennachu", "apparam", "aprom",
    "mattum", "kooda", "illai"
}


# Words that are common English words and should not
# independently trigger Tanglish detection.
ENGLISH_COMMON_WORDS = {
    "a", "an", "the", "is", "are", "was", "were",
    "am", "do", "does", "did", "what", "where",
    "when", "why", "how", "who", "which",
    "can", "could", "would", "should",
    "will", "shall", "have", "has", "had",
    "i", "you", "he", "she", "it", "we", "they",
    "me", "my", "your", "our", "their",
    "this", "that", "these", "those",
    "and", "or", "but", "if", "then",
    "not", "yes", "no", "ok", "okay",
    "hello", "hi", "hey", "thanks"
}


def _contains_tamil_script(message):
    return any(
        "\u0B80" <= char <= "\u0BFF"
        for char in message
    )


def _contains_english_script(message):
    return any(
        "a" <= char.lower() <= "z"
        for char in message
    )


def _extract_english_words(message):
    return set(
        re.findall(r"[a-zA-Z]+", message.lower())
    )


def _has_tanglish_words(words):
    return bool(words.intersection(TANGLISH_WORDS))


def _is_english_only_common(words):
    if not words:
        return True

    return words.issubset(ENGLISH_COMMON_WORDS)


def detect_language(message):
    """
    Detect the language used in a message.

    Returns:
        tamil
        english
        tanglish
        mixed
        unknown
    """

    if not isinstance(message, str):
        return "unknown"

    message = unicodedata.normalize("NFC", message).strip()

    if not message:
        return "unknown"

    has_tamil_script = _contains_tamil_script(message)
    has_english_script = _contains_english_script(message)

    words = _extract_english_words(message)

    has_tanglish = _has_tanglish_words(words)

    # Tamil script + English alphabet
    if has_tamil_script and has_english_script:
        return "mixed"

    # Tamil script only
    if has_tamil_script:
        return "tamil"

    # Tanglish words in English alphabet
    if has_tanglish:
        return "tanglish"

    # English alphabet only
    if has_english_script:
        return "english"

    return "unknown"


def get_language_details(message):
    """
    Return language detection information.
    """

    language = detect_language(message)

    words = _extract_english_words(message)

    return {
        "original": message,
        "language": language,
        "has_tamil_script": _contains_tamil_script(message)
        if isinstance(message, str) else False,
        "has_english_script": _contains_english_script(message)
        if isinstance(message, str) else False,
        "has_tanglish_words": _has_tanglish_words(words),
        "word_count": len(words)
    }


def is_supported_language(message):
    """
    Check whether MADDY can process the detected language.
    """

    return detect_language(message) in {
        "tamil",
        "english",
        "tanglish",
        "mixed"
    }