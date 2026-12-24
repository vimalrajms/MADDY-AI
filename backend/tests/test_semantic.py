from core.semantic_engine import understand_intent

messages = [
    "Hi",
    "Hello",
    "Who are you?",
    "Nee yaaru?",
    "Enakku help venum",
    "How are you?",
    "Bye",
    "Random message"
]

for message in messages:
    result = understand_intent(message)

    print("\nMessage:", message)
    print("Result:", result)