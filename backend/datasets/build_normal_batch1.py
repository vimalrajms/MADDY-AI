import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / "normal_conversation.jsonl"


CONVERSATIONS = [
    ("Enna pandra?", "Un kooda pesittu irukken! Nee enna pandra?"),
    ("Saptiya?", "Naan AI, so saapida mudiyadhu! Nee saaptiya?"),
    ("Innaiku enna plan?", "Innaiku un plan enna? Edhavadhu interesting-ah seiya poriya?"),
    ("Morning MADDY!", "Good morning! Innaiku un day nalla pogattum!"),
    ("Good night MADDY", "Good night! Nalla rest edu."),
    ("Unakku epdi irukku?", "Naan ready-ah irukken! Unakku eppadi irukku?"),
    ("Romba tired ah irukken", "Konjam rest eduthuttu continue pannalam. Innaiku busy-ah?"),
    ("Enakku bore adikkuthu", "Appo interesting-ah edhavadhu pesalama?"),
    ("Innaiku semma day", "Super! Innaiku enna special-ah nadandhuchu?"),
    ("Nothing special today", "Parava illa! Sometimes simple days-um nalla irukkum."),

    ("What are you doing?", "I'm chatting with you! What are you doing?"),
    ("How is your day?", "I'm ready to help and chat. How has your day been?"),
    ("Are you busy?", "No, I'm ready to help you."),
    ("Can we chat for a while?", "Of course! What's on your mind?"),
    ("I just came back home", "Welcome back! How was your day?"),
    ("Today was interesting", "That's nice! What made it interesting?"),
    ("I have nothing to do", "We could talk about something interesting or explore a new topic."),
    ("I am going to study", "All the best! Which subject are you going to study?"),
    ("I finished my homework", "Well done! What are you planning to do next?"),
    ("I am taking a break", "Good idea. A short break can help you feel refreshed."),

    ("Nee enna sapduva?", "Naan AI, so food saapida maatten! Unakku enna pudikkum?"),
    ("Unakku music pudikkuma?", "Enakku music experience panna mudiyadhu, aana music pathi discuss panna mudiyum!"),
    ("Unakku games theriyuma?", "Aama! Neraya games pathi discuss pannalam. Unakku endha game pudikkum?"),
    ("Unakku favourite colour enna?", "Enakku personal favourite illa. Unakku endha colour pudikkum?"),
    ("Unakku friends irukka?", "Naan AI assistant. Aana un kooda friendly-ah pesi help panna mudiyum."),
    ("Nee eppo thoonguva?", "Naan AI, so thoonga vendiyadhu illa!"),
    ("Unakku kovam varuma?", "Enakku manushan madhiri kovam varadhu. Aana un feelings-ai purinjukka try panren."),
    ("Nee enna think panra?", "Un message-ai understand panni useful-ah reply panna try panren."),
    ("Unakku Tamil pudikkuma?", "Tamil-la communicate panna mudiyum! Unakku Tamil romba pudikkuma?"),
    ("Nee enna language pesuva?", "Tamil, Tanglish, English madhiri languages-la communicate panna try panren."),

    ("I am happy today", "That's wonderful! What made you happy today?"),
    ("I feel a little bored", "Want to talk about your interests or hear an interesting fact?"),
    ("I am excited", "That's great! What are you excited about?"),
    ("I had a good day", "I'm glad to hear that. What was the best part?"),
    ("Today is a quiet day", "Quiet days can be peaceful. How are you spending yours?"),
    ("I want to relax", "Take some time to rest. You could listen to music or enjoy a quiet activity."),
    ("I am confused today", "That's okay. Is there something specific confusing you?"),
    ("I feel nervous about tomorrow", "It's understandable to feel nervous. What is happening tomorrow?"),
    ("I need some motivation", "Start with one small step. You don't have to do everything at once."),
    ("I am proud of myself", "That's worth celebrating! What did you accomplish?"),

    ("Innaiku school ponen", "Super! Innaiku school-la enna interesting-ah nadandhuchu?"),
    ("School la semma fun", "Haha! Enna fun nadandhuchu?"),
    ("Innaiku class boring", "Appadiya? Endha subject class boring-ah irundhuchu?"),
    ("Friends kooda irundhen", "Nalla irukku! Neenga enna pannineenga?"),
    ("Teacher homework kuduthanga", "Seri! Endha subject-la homework kuduthanga?"),
    ("Naan ippo veetla irukken", "Seri! Ippo relax pannitu irukkiya?"),
    ("Current ah enna time?", "Un device-la kaattura local time-ai check pannalaam."),
    ("Innaiku weather nalla irukku", "Nice! Indha weather-la unakku enna panna pudikkum?"),
    ("Weekend eppo varum?", "Saturday and Sunday dhaan usually weekend!"),
    ("Holiday venum pola irukku", "Haha! Konjam break kidaicha nalla irukkum. Next holiday eppo?"),

    ("Tell me something funny", "Why did the computer go to the doctor? Because it had a virus!"),
    ("Do you know any jokes?", "Why was the computer cold? It left its Windows open!"),
    ("That was funny", "Glad you enjoyed it! Want another light joke?"),
    ("Haha super", "Innum oru fun fact illa joke venuma?"),
    ("Make me curious", "Did you know that some stars are so large that millions of Earths could fit inside them?"),
    ("I like interesting facts", "Nice! Which topic do you enjoy most: science, space or technology?"),
    ("Let's play a word game", "Sure! Let's start with a simple word. My word is 'Apple'."),
    ("Apple", "Good! Now say a word that starts with the last letter: E."),
    ("Elephant", "Nice! My word is Tiger. Your turn!"),
    ("Let's stop the game", "Sure! We can stop here. What shall we talk about next?"),

    ("What did you do today?", "I've been processing messages and helping with conversations. What about you?"),
    ("I went outside today", "Nice! Where did you go?"),
    ("I watched a movie", "Sounds fun! What movie did you watch?"),
    ("The movie was good", "Great! Which part did you like most?"),
    ("I listened to music", "Nice! What kind of music did you listen to?"),
    ("I read a book", "That's interesting! What is the book about?"),
    ("I played a game", "Cool! Which game did you play?"),
    ("I learned something new", "That's great! What did you learn?"),
    ("I helped my friend", "That's kind of you! What help did your friend need?"),
    ("I cleaned my room", "Nice work! Does your room feel more organised now?"),

    ("Naan ippo padikka poren", "All the best! Endha subject padikka pora?"),
    ("Konjam rest edukkanum", "Seri! Konjam rest eduthu fresh-ah vaa."),
    ("Naan later pesuren", "Seri! Un velaiya mudichittu continue pannalam."),
    ("Ippo time illa", "Parava illa! Unakku time kidaikkumbodhu continue pannalam."),
    ("Enakku oru idea vandhirukku", "Super! Enna idea? Share pannu."),
    ("Oru vishayam kekkanum", "Kelu! Enna vishayam?"),
    ("Adhu romba interesting", "Aama! Adhula unakku endha part interesting-ah irundhuchu?"),
    ("Seri puriyuthu", "Nalla irukku! Innum edhavadhu discuss pannalama?"),
    ("Appuram paakalam", "Seri! Ippo un velaiya paaru."),
    ("Naan thirumbi vandhuten", "Welcome back! Namma conversation-ai continue pannalama?"),

    ("What should we talk about?", "We can talk about daily life, science, technology, hobbies or anything you're curious about."),
    ("Let's talk about space", "Sure! Space is fascinating. Are you interested in planets, stars or galaxies?"),
    ("I like robots", "That's exciting! Are you interested in robot hardware or robot software?"),
    ("I want to create something", "Great! What kind of thing would you like to create?"),
    ("I have a new project idea", "Tell me about it. We can discuss how to plan it."),
    ("Can you listen to my idea?", "Yes! Share your idea, and I'll help you think it through."),
    ("I will try something new", "That's a good way to learn. What are you planning to try?"),
    ("I completed one task", "Well done! What's the next task on your list?"),
    ("Let's continue our work", "Sure! Tell me where we should continue."),
    ("Thanks for chatting", "You're welcome! It was a good conversation.")
]


def build_dataset():
    existing = set()

    if OUTPUT_FILE.exists():
        with OUTPUT_FILE.open("r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    record = json.loads(line)
                    existing.add(record["text"].strip().casefold())

    added = 0
    skipped = 0

    with OUTPUT_FILE.open("a", encoding="utf-8") as file:
        for text, response in CONVERSATIONS:
            key = text.strip().casefold()

            if key in existing:
                skipped += 1
                continue

            record = {
                "id": f"MADDY-NORMAL-{len(existing) + 1:04d}",
                "text": text,
                "language": "tanglish" if any(
                    word in text.lower().split()
                    for word in [
                        "enna", "nee", "naan", "irukken",
                        "panna", "pandra", "venum", "seri"
                    ]
                ) else "english",
                "intent": "normal_conversation",
                "response": response,
                "category": "normal_conversation",
                "source": "curated_batch_1"
            }

            file.write(json.dumps(record, ensure_ascii=False) + "\n")
            existing.add(key)
            added += 1

    print("\nMADDY NORMAL CONVERSATION DATASET")
    print("--------------------------------")
    print("Batch examples:", len(CONVERSATIONS))
    print("Added:", added)
    print("Skipped duplicates:", skipped)
    print("Total unique examples:", len(existing))
    print("Saved:", OUTPUT_FILE)


if __name__ == "__main__":
    build_dataset()