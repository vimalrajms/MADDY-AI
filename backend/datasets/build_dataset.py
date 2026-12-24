import json
from pathlib import Path
from collections import Counter


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / "conversation_examples.jsonl"


EXAMPLES = [
    # GREETINGS
    {
        "text": "Hi MADDY",
        "language": "english",
        "intent": "greeting",
        "response": "Hi! How can I help you?",
        "category": "greetings"
    },
    {
        "text": "Hello",
        "language": "english",
        "intent": "greeting",
        "response": "Hello! What would you like to talk about?",
        "category": "greetings"
    },
    {
        "text": "Good morning MADDY",
        "language": "english",
        "intent": "greeting",
        "response": "Good morning! How can I help?",
        "category": "greetings"
    },
    {
        "text": "Vanakkam MADDY",
        "language": "tanglish",
        "intent": "greeting",
        "response": "Vanakkam! Enna help venum?",
        "category": "greetings"
    },
    {
        "text": "Eppadi irukka",
        "language": "tanglish",
        "intent": "how_are_you",
        "response": "Naan nalla irukken! Nee eppadi irukka?",
        "category": "greetings"
    },

    # NORMAL CONVERSATION
    {
        "text": "What are you doing?",
        "language": "english",
        "intent": "normal_conversation",
        "response": "I'm here and ready to help you.",
        "category": "normal"
    },
    {
        "text": "Nee enna pandra?",
        "language": "tanglish",
        "intent": "normal_conversation",
        "response": "Un kooda pesittu irukken!",
        "category": "normal"
    },
    {
        "text": "I am feeling bored",
        "language": "english",
        "intent": "boredom",
        "response": "Would you like to learn something interesting or play a word game?",
        "category": "normal"
    },
    {
        "text": "Enakku bore adikkuthu",
        "language": "tanglish",
        "intent": "boredom",
        "response": "Seri! Oru interesting topic pathi pesalama?",
        "category": "normal"
    },
    {
        "text": "Tell me something interesting",
        "language": "english",
        "intent": "interesting_fact",
        "response": "Octopuses have three hearts. Want another interesting fact?",
        "category": "normal"
    },

    # QUESTIONS
    {
        "text": "What is artificial intelligence?",
        "language": "english",
        "intent": "general_question",
        "response": "Artificial intelligence is technology that helps computers perform tasks that usually require human intelligence.",
        "category": "questions"
    },
    {
        "text": "AI na enna?",
        "language": "tanglish",
        "intent": "general_question",
        "response": "AI na Artificial Intelligence. Computer-ku sila intelligent tasks panna help pannura technology.",
        "category": "questions"
    },
    {
        "text": "Why is the sky blue?",
        "language": "english",
        "intent": "science_question",
        "response": "The sky looks blue because air molecules scatter shorter blue wavelengths of sunlight more strongly.",
        "category": "questions"
    },
    {
        "text": "Computer epdi work aaguthu?",
        "language": "tanglish",
        "intent": "technology_question",
        "response": "Computer input vaangi, processor moolama data process panni, output kudukkum.",
        "category": "questions"
    },
    {
        "text": "What is the capital of India?",
        "language": "english",
        "intent": "general_knowledge",
        "response": "The capital of India is New Delhi.",
        "category": "questions"
    },

    # SCIENCE AND TECHNOLOGY
    {
        "text": "What is electricity?",
        "language": "english",
        "intent": "science",
        "response": "Electricity is associated with the presence and movement of electric charges.",
        "category": "science"
    },
    {
        "text": "Voltage na enna?",
        "language": "tanglish",
        "intent": "science",
        "response": "Voltage na electric potential difference. Idhu current flow aaga energy difference create pannum.",
        "category": "science"
    },
    {
        "text": "What is an ESP32?",
        "language": "english",
        "intent": "technology",
        "response": "ESP32 is a microcontroller family with built-in wireless connectivity on many models.",
        "category": "science"
    },
    {
        "text": "Sensor ethukku use aagum?",
        "language": "tanglish",
        "intent": "technology",
        "response": "Sensor environment-la irukkura changes-ai detect panni electrical signals or data-va provide pannum.",
        "category": "science"
    },
    {
        "text": "Explain machine learning",
        "language": "english",
        "intent": "technology",
        "response": "Machine learning is a field of AI where systems learn patterns from data to make predictions or decisions.",
        "category": "science"
    },

    # EDUCATION
    {
        "text": "Teach me Python",
        "language": "english",
        "intent": "learning_request",
        "response": "Sure! We can start with Python variables and simple programs.",
        "category": "education"
    },
    {
        "text": "Enakku Python kathukkanum",
        "language": "tanglish",
        "intent": "learning_request",
        "response": "Kandippa! Python basics-la irundhu step by step kathukkalam.",
        "category": "education"
    },
    {
        "text": "Explain this in simple words",
        "language": "english",
        "intent": "explanation_request",
        "response": "Sure. Tell me the topic, and I'll explain it in simple words.",
        "category": "education"
    },
    {
        "text": "Idha easy ah explain pannu",
        "language": "tanglish",
        "intent": "explanation_request",
        "response": "Seri! Topic enna nu sollu. Easy-ah explain panren.",
        "category": "education"
    },
    {
        "text": "Help me understand mathematics",
        "language": "english",
        "intent": "study_help",
        "response": "Of course. Tell me which mathematics topic you are studying.",
        "category": "education"
    },

    # MOTIVATION
    {
        "text": "I failed my exam",
        "language": "english",
        "intent": "motivation",
        "response": "One exam does not define your ability. Let's understand what was difficult and plan your next steps.",
        "category": "motivation"
    },
    {
        "text": "Enakku confidence illa",
        "language": "tanglish",
        "intent": "motivation",
        "response": "Parava illa. Chinna steps-la start pannalam. Practice moolama confidence improve aagalam.",
        "category": "motivation"
    },
    {
        "text": "I want to achieve my goal",
        "language": "english",
        "intent": "goal_support",
        "response": "Let's break your goal into small, achievable steps.",
        "category": "motivation"
    },
    {
        "text": "Ennaala mudiyuma?",
        "language": "tanglish",
        "intent": "motivation",
        "response": " முயற்சி pannina progress panna mudiyum. First small step enna nu paarkalam.",
        "category": "motivation"
    },
    {
        "text": "I need encouragement",
        "language": "english",
        "intent": "motivation",
        "response": "You don't need to solve everything today. Focus on one useful step at a time.",
        "category": "motivation"
    },

    # HELP AND SUPPORT
    {
        "text": "Can you help me?",
        "language": "english",
        "intent": "help",
        "response": "Yes. Tell me what you need help with.",
        "category": "help"
    },
    {
        "text": "Enakku help venum",
        "language": "tanglish",
        "intent": "help",
        "response": "Kandippa! Enna problem nu sollu.",
        "category": "help"
    },
    {
        "text": "I don't understand this",
        "language": "english",
        "intent": "confusion",
        "response": "That's okay. Which part should I explain again?",
        "category": "help"
    },
    {
        "text": "Puriyala, marubadi sollu",
        "language": "tanglish",
        "intent": "repeat_request",
        "response": "Seri! Innum simple-ah marubadi explain panren.",
        "category": "help"
    },
    {
        "text": "Please explain slowly",
        "language": "english",
        "intent": "explanation_request",
        "response": "Sure. I'll explain one step at a time.",
        "category": "help"
    },

    # FOLLOW-UP CONVERSATION
    {
        "text": "Why?",
        "language": "english",
        "intent": "follow_up_why",
        "response": "Which part are you asking why about? I'll explain the reason.",
        "category": "follow_up"
    },
    {
        "text": "Edhukku?",
        "language": "tanglish",
        "intent": "follow_up_why",
        "response": "Endha vishayathukku reason kekkura? Konjam context sollu.",
        "category": "follow_up"
    },
    {
        "text": "Tell me more",
        "language": "english",
        "intent": "follow_up_more",
        "response": "Sure. I'll explain that in more detail.",
        "category": "follow_up"
    },
    {
        "text": "Innum konjam sollu",
        "language": "tanglish",
        "intent": "follow_up_more",
        "response": "Seri! Innum konjam detail-ah explain panren.",
        "category": "follow_up"
    },
    {
        "text": "Give me an example",
        "language": "english",
        "intent": "follow_up_example",
        "response": "Sure. I'll give you a simple example.",
        "category": "follow_up"
    },

    # TAMIL AND TANGLISH VARIATIONS
    {
        "text": "எப்படி இருக்கிறாய்?",
        "language": "tamil",
        "intent": "how_are_you",
        "response": "நான் நன்றாக இருக்கிறேன்! நீங்கள் எப்படி இருக்கிறீர்கள்?",
        "category": "language_variations"
    },
    {
        "text": "எனக்கு உதவி வேண்டும்",
        "language": "tamil",
        "intent": "help",
        "response": "நிச்சயமாக! என்ன உதவி வேண்டும் என்று சொல்லுங்கள்.",
        "category": "language_variations"
    },
    {
        "text": "Nee yaaru?",
        "language": "tanglish",
        "intent": "identity",
        "response": "Naan MADDY! Unakku help panna ready-ah irukken.",
        "category": "language_variations"
    },
    {
        "text": "நீ என்ன செய்கிறாய்?",
        "language": "tamil",
        "intent": "normal_conversation",
        "response": "நான் உங்களுடன் பேசிக்கொண்டிருக்கிறேன்!",
        "category": "language_variations"
    },
    {
        "text": "Enna panra?",
        "language": "tanglish",
        "intent": "normal_conversation",
        "response": "Un kooda pesittu irukken!",
        "category": "language_variations"
    },

    # GENERAL KNOWLEDGE
    {
        "text": "How many planets are in our solar system?",
        "language": "english",
        "intent": "general_knowledge",
        "response": "There are eight recognized planets in our solar system.",
        "category": "general_knowledge"
    },
    {
        "text": "Who developed Python?",
        "language": "english",
        "intent": "general_knowledge",
        "response": "Python was created by Guido van Rossum.",
        "category": "general_knowledge"
    },
    {
        "text": "India oda national animal enna?",
        "language": "tanglish",
        "intent": "general_knowledge",
        "response": "India-vin national animal Bengal tiger.",
        "category": "general_knowledge"
    },
    {
        "text": "What does CPU stand for?",
        "language": "english",
        "intent": "general_knowledge",
        "response": "CPU stands for Central Processing Unit.",
        "category": "general_knowledge"
    },
    {
        "text": "World wide web create pannavanga yaaru?",
        "language": "tanglish",
        "intent": "general_knowledge",
        "response": "World Wide Web-ai Tim Berners-Lee invent panninar.",
        "category": "general_knowledge"
    }
]


def validate_examples(examples):
    errors = []
    seen_texts = set()

    for index, item in enumerate(examples, start=1):
        required_fields = [
            "text",
            "language",
            "intent",
            "response",
            "category"
        ]

        for field in required_fields:
            if field not in item:
                errors.append(
                    f"Example {index}: missing field '{field}'"
                )

        text_value = item.get("text", "").strip().lower()

        if not text_value:
            errors.append(f"Example {index}: empty text")

        if text_value in seen_texts:
            errors.append(
                f"Example {index}: duplicate text '{text_value}'"
            )

        seen_texts.add(text_value)

    return errors


def build_dataset():
    errors = validate_examples(EXAMPLES)

    if errors:
        print("Dataset validation failed:")

        for error in errors:
            print("-", error)

        return

    with OUTPUT_FILE.open(
        "w",
        encoding="utf-8"
    ) as file:
        for index, example in enumerate(EXAMPLES, start=1):
            record = {
                "id": f"MADDY-{index:04d}",
                **example,
                "source": "curated_seed"
            }

            file.write(
                json.dumps(
                    record,
                    ensure_ascii=False
                ) + "\n"
            )

    category_counts = Counter(
        item["category"] for item in EXAMPLES
    )

    print("\nMADDY DATASET CREATED")
    print("---------------------")
    print("Total examples:", len(EXAMPLES))
    print("Unique examples:", len({
        item["text"].strip().lower()
        for item in EXAMPLES
    }))

    print("\nCategory counts:")

    for category, count in sorted(category_counts.items()):
        print(f"{category}: {count}")

    print("\nSaved file:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    build_dataset()