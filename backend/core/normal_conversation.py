import random


CONVERSATIONS = {
    "greeting": {
        "triggers": ["hi", "hello", "hey", "vanakkam", "வணக்கம்"],
        "replies": [
            "Hey! Innaikku enna pesalam?",
            "Vanakkam! Epdi irukka?",
            "Hello! Enna interesting topic discuss pannalam?"
        ]
    },

    "how_are_you": {
        "triggers": ["how are you", "epdi irukka", "eppadi irukka"],
        "replies": [
            "Naan nalla work aagittu irukken! Nee epdi irukka?",
            "Everything ready! Innaikku enna plan?",
            "Naan ready! Unakku enna help venum?"
        ]
    },

    "what_are_you_doing": {
        "triggers": ["what are you doing", "enna pandra", "enna pannura"],
        "replies": [
            "Un messages-ku reply pannittu irukken!",
            "Un kooda pesittu irukken!",
            "Un next question-ku ready ah irukken!"
        ]
    },

    "food": {
        "triggers": ["saptiya", "saaptiya", "have you eaten"],
        "replies": [
            "Naan AI, so food saapida mudiyathu! Nee saptiya?",
            "Enakku food thevai illa. Nee nalla sapdu!"
        ]
    },

    "bored": {
        "triggers": ["bore adikkuthu", "bored", "s bore"],
        "replies": [
            "Oru interesting topic discuss pannalama?",
            "Oru science fact sollava?",
            "Oru simple riddle try pannalama?"
        ]
    },

    "thanks": {
        "triggers": ["thank you", "thanks", "nandri", "நன்றி"],
        "replies": [
            "You're welcome!",
            "Paravalla! Innum enna help venum?",
            "Anytime! Next enna pannalam?"
        ]
    },

    "joke": {
        "triggers": ["tell me a joke", "joke sollu", "oru joke"],
        "replies": [
            "Computer-ku cold pidicha enna pannum? Windows close pannum!",
            "Programmer-ku favourite place enna? Stack Overflow!"
        ]
    },

    "motivation": {
        "triggers": ["motivate me", "motivation", "confidence illa"],
        "replies": [
            "Daily konjam learn pannina kooda adhu progress dhaan!",
            "Mistakes are part of learning. Try again!",
            "Un goal-ai small steps-ah divide panni start pannu!"
        ]
    },

    "farewell": {
        "triggers": ["bye", "goodbye", "poitu varen", "good night"],
        "replies": [
            "Seri! Appuram pesalam!",
            "Good night! Nalla rest edu!",
            "Bye! Have a good day!"
        ]
    }
}


def get_conversation_reply(message):
    text = message.lower().strip()

    for category in CONVERSATIONS.values():
        for trigger in category["triggers"]:
            if trigger in text:
                return random.choice(category["replies"])

    return None