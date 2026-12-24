def detect_intent(message):
    text = message.lower().strip()

    intents = {
        "greeting": [
            "hello", "hi", "hey", "vanakkam", "வணக்கம்"
        ],
        "identity": [
            "your name", "un name", "உன் பெயர்"
        ],
        "remember": [
            "nabakam vechchiko",
            "nabakam vachiko",
            "nabakam vechchikanum",
            "nabakam",
            "நினைவில் வைத்துக்கொள்",
            "ஞாபகம் வைத்துக்கோ"
        ],
        "retrieve_memory": [
            "what do you remember",
            "enna nabakam",
            "enna sonnen",
            "நான் என்ன சொன்னேன்"
        ],
        "farewell": [
            "bye", "goodbye", "poitu varen"
        ],
        "help": [
            "help", "udhavi", "உதவி"
        ]
    }

    for intent, keywords in intents.items():
        if any(word in text for word in keywords):
            return intent

    return "general"