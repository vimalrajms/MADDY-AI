import json
from pathlib import Path
from collections import Counter


DATASET_FILE = Path(__file__).resolve().parent / "conversation_examples.jsonl"


def load_dataset():
    if not DATASET_FILE.exists():
        raise FileNotFoundError(
            f"Dataset file not found: {DATASET_FILE}"
        )

    examples = []

    with DATASET_FILE.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            try:
                item = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(
                    f"Invalid JSON at line {line_number}: {error}"
                )

            required_fields = [
                "id",
                "text",
                "language",
                "intent",
                "response",
                "category"
            ]

            for field in required_fields:
                if field not in item:
                    raise ValueError(
                        f"Missing field '{field}' at line {line_number}"
                    )

            examples.append(item)

    return examples


def get_dataset_stats():
    examples = load_dataset()

    return {
        "total": len(examples),
        "languages": dict(
            Counter(item["language"] for item in examples)
        ),
        "intents": dict(
            Counter(item["intent"] for item in examples)
        ),
        "categories": dict(
            Counter(item["category"] for item in examples)
        )
    }


def get_examples_by_intent(intent):
    examples = load_dataset()

    return [
        item for item in examples
        if item["intent"] == intent
    ]


def search_examples(query):
    query = query.strip().lower()

    if not query:
        return []

    examples = load_dataset()

    return [
        item for item in examples
        if query in item["text"].lower()
    ]


if __name__ == "__main__":
    stats = get_dataset_stats()

    print("\nMADDY DATASET LOADER")
    print("--------------------")
    print("Total:", stats["total"])

    print("\nLanguages:")
    for name, count in stats["languages"].items():
        print(name, ":", count)

    print("\nIntents:")
    for name, count in stats["intents"].items():
        print(name, ":", count)

    print("\nCategories:")
    for name, count in stats["categories"].items():
        print(name, ":", count)