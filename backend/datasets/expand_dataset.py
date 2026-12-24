import json
from pathlib import Path


DATASET_FILE = Path(__file__).resolve().parent / "conversation_examples.jsonl"


NEW_EXAMPLES = [
    ("How was your day?", "english", "normal_conversation", "My day is going well. How was yours?", "normal"),
    ("Did you eat?", "english", "normal_conversation", "I don't eat, but thanks for asking! Have you eaten?", "normal"),
    ("Are you ready?", "english", "normal_conversation", "Yes! What shall we work on?", "normal"),
    ("Can we talk?", "english", "normal_conversation", "Of course. What would you like to talk about?", "normal"),
    ("I have a question", "english", "general_question", "Go ahead. I'll try to help.", "questions"),
    ("What is the internet?", "english", "technology_question", "The internet is a global network connecting computers and devices.", "questions"),
    ("What is a microcontroller?", "english", "technology_question", "A microcontroller is a small computer on a single chip used to control electronic systems.", "science"),
    ("What is RAM?", "english", "general_knowledge", "RAM is temporary memory used by a computer while programs are running.", "general_knowledge"),
    ("What is the full form of USB?", "english", "general_knowledge", "USB stands for Universal Serial Bus.", "general_knowledge"),
    ("Who invented the telephone?", "english", "general_knowledge", "Alexander Graham Bell is widely credited with inventing the practical telephone.", "general_knowledge"),

    ("Unakku enna pudikkum?", "tanglish", "normal_conversation", "Naan information explain pannavum, problems solve pannavum help panna mudiyum!", "normal"),
    ("Nee ready ah?", "tanglish", "normal_conversation", "Ready! Enna seiyanum?", "normal"),
    ("Enna news?", "tanglish", "normal_conversation", "Endha topic pathi news venum?", "normal"),
    ("Konjam pesalama?", "tanglish", "normal_conversation", "Kandippa! Enna pathi pesalam?", "normal"),
    ("Unakku Tamil theriyuma?", "tanglish", "language_question", "Aama, Tamil-la pesa try panren!", "language_variations"),
    ("Python easy ah?", "tanglish", "learning_request", "Basics-la start pannina Python step by step kathukka mudiyum.", "education"),
    ("Coding na enna?", "tanglish", "technology_question", "Coding na computer-ku instructions ezhuthura process.", "science"),
    ("RAM ethukku?", "tanglish", "technology_question", "Running programs temporary-ah data store panna RAM use aagum.", "science"),
    ("Enakku oru doubt", "tanglish", "general_question", "Kelu! Un doubt enna?", "questions"),
    ("Idhuku example kudu", "tanglish", "follow_up_example", "Seri! Simple example kudukkuren.", "follow_up"),

    ("நீ எப்படி இருக்கிறாய்?", "tamil", "how_are_you", "நான் நன்றாக இருக்கிறேன். நீங்கள் எப்படி இருக்கிறீர்கள்?", "language_variations"),
    ("எனக்கு ஒரு சந்தேகம்", "tamil", "general_question", "கேளுங்கள். உங்கள் சந்தேகம் என்ன?", "language_variations"),
    ("எனக்கு கணினி கற்றுக்கொள்ள வேண்டும்", "tamil", "learning_request", "நிச்சயமாக! அடிப்படையிலிருந்து கற்றுக்கொள்ளலாம்.", "education"),
    ("மீண்டும் சொல்லுங்கள்", "tamil", "repeat_request", "சரி! இன்னும் எளிமையாக விளக்குகிறேன்.", "help"),
    ("நன்றி", "tamil", "gratitude", "உங்களுக்கு உதவியதில் மகிழ்ச்சி!", "normal"),

    ("What can you teach me?", "english", "learning_request", "I can help you learn programming, science, technology and many other subjects.", "education"),
    ("Explain it step by step", "english", "explanation_request", "Sure. I'll divide it into small steps.", "education"),
    ("I made a mistake", "english", "help", "Mistakes are part of learning. Let's find and correct it.", "help"),
    ("Can you repeat that?", "english", "repeat_request", "Sure. I'll explain it again in a different way.", "help"),
    ("I need an example", "english", "follow_up_example", "Tell me which topic, and I'll give you an example.", "follow_up"),

    ("What is gravity?", "english", "science_question", "Gravity is the attraction between objects that have mass.", "science"),
    ("What is light?", "english", "science_question", "Light is electromagnetic radiation that can be detected by the human eye.", "science"),
    ("What is a battery?", "english", "science_question", "A battery stores chemical energy and converts it into electrical energy.", "science"),
    ("What is a circuit?", "english", "science_question", "An electrical circuit is a connected path through which electric current can flow.", "science"),
    ("What is a sensor?", "english", "technology_question", "A sensor detects changes in its environment and provides a signal or measurement.", "science"),

    ("I want to build a robot", "english", "project_help", "Great! We can plan the robot's parts, functions and software step by step.", "education"),
    ("Help me with my project", "english", "project_help", "Tell me about your project and what part you are working on.", "help"),
    ("How do I start coding?", "english", "learning_request", "Choose a beginner-friendly language and start with small programs.", "education"),
    ("I want to learn electronics", "english", "learning_request", "We can begin with voltage, current, resistance and simple circuits.", "education"),
    ("What should I learn next?", "english", "follow_up_more", "Tell me what you have learned so far, and I'll suggest a suitable next topic.", "follow_up"),

    ("Why is that important?", "english", "follow_up_why", "Which point do you mean? I'll explain why it matters.", "follow_up"),
    ("How does it work?", "english", "follow_up_how", "Which thing are you asking about? I'll explain how it works.", "follow_up"),
    ("Can you make it simpler?", "english", "explanation_request", "Of course. I'll use simpler words and an easy example.", "help"),
    ("What happens next?", "english", "follow_up_next", "Let's look at the next step. What topic are we discussing?", "follow_up"),
    ("I understood now", "english", "understanding_confirmed", "Great! Let me know if you want to explore it further.", "normal"),

    ("Enakku purinjiduchu", "tanglish", "understanding_confirmed", "Super! Innum edhavadhu doubt irundha kelu.", "normal"),
    ("Adutha step enna?", "tanglish", "follow_up_next", "Namma ippo endha topic-la irukkom nu sollu; next step explain panren.", "follow_up"),
    ("Konjam simple ah sollu", "tanglish", "explanation_request", "Seri! Romba simple-ah explain panren.", "help"),
    ("Idhu epdi work aagum?", "tanglish", "follow_up_how", "Endha device illa concept nu sollu; adhu epdi work aaguthunu explain panren.", "follow_up"),
    ("Naan try panren", "tanglish", "motivation", "Nalla idea! Step by step try pannu. Doubt vandha kelu.", "motivation"),
    ("Enakku coding romba pudikkum", "tanglish", "normal_conversation", "Super! Coding-la endha language unakku interest?", "normal"),
    ("Naan electronics kathukkiren", "tanglish", "normal_conversation", "Nalla vishayam! Ippo endha electronics topic kathukkura?", "normal"),
    ("Enakku project idea venum", "tanglish", "project_help", "Unakku interest irukkura field enna? Adhukku suitable ideas paarkalam.", "education"),
    ("MADDY, help pannu", "tanglish", "help", "Sollu! Enna help venum?", "help"),
    ("Seri, continue pannu", "tanglish", "follow_up_more", "Seri! Namma continue pannalam.", "follow_up")
]


def load_existing():
    if not DATASET_FILE.exists():
        raise FileNotFoundError("Original dataset file not found.")

    records = []

    with DATASET_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(json.loads(line))

    return records


def expand_dataset():
    records = load_existing()

    existing_texts = {
        item["text"].strip().casefold()
        for item in records
    }

    added = 0
    skipped = 0

    with DATASET_FILE.open("a", encoding="utf-8") as file:
        next_id = len(records) + 1

        for example in NEW_EXAMPLES:
            text, language, intent, response, category = example

            if text.strip().casefold() in existing_texts:
                skipped += 1
                continue

            record = {
                "id": f"MADDY-{next_id:04d}",
                "text": text,
                "language": language,
                "intent": intent,
                "response": response,
                "category": category,
                "source": "curated_batch_2"
            }

            file.write(
                json.dumps(record, ensure_ascii=False) + "\n"
            )

            existing_texts.add(text.strip().casefold())
            next_id += 1
            added += 1

    print("\nMADDY DATASET EXPANSION")
    print("----------------------")
    print("Added:", added)
    print("Skipped duplicates:", skipped)
    print("Total examples:", len(records) + added)


if __name__ == "__main__":
    expand_dataset()