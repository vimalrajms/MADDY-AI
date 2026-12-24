from core.understanding_engine import understand_message

messages = [
    "Hi",
    "Ena panra?",
    "Nee yaaru?",
    "Enaku help venum",
    "நீ எப்படி இருக்கிறாய்?",
    "Random message"
]

for message in messages:
    result = understand_message(message)

    print("\nOriginal:", result["original"])
    print("Normalized:", result["normalized"])
    print("Language:", result["language"])
    print("Intent:", result["intent"])
    print("Confidence:", result["confidence"])
    print("Status:", result["status"])