from core.nlu_engine import understand_text


test_messages = [
    "Enna pandra?",
    "Ena panra?",
    "epd irka?",
    "Enaku help venum",
    "Naan nalaiku varen",
    "நீ எப்படி இருக்கிறாய்?",
    "Enakku science romba pudikkum",
    "Enaku theriyala",
    "Nee enna panra",
    "Enakku Python kathukanum",
    "What are you doing?",
    "எனக்கு help வேண்டும்",
    "Enaku oru doubt irukku"
]


for message in test_messages:
    result = understand_text(message)

    print("\nOriginal:", result["original"])
    print("Normalized:", result["normalized"])
    print("Language:", result["language"])