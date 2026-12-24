from core.nlu_engine import understand_text
from core.semantic_engine import understand_intent
from core.language_engine import detect_language


def understand_message(message):

    # 1. Validate input
    if not isinstance(message, str) or not message.strip():
        return {
            "original": message,
            "normalized": "",
            "language": "unknown",
            "intent": "unknown",
            "confidence": 0.0,
            "status": "needs_clarification",
            "matched_pattern": None
        }

    # 2. NLU Engine
    nlu_result = understand_text(message)

    normalized = nlu_result.get("normalized", message.strip())

    # 3. Language Engine
    language = detect_language(message)

    # 4. Semantic Engine
    semantic_result = understand_intent(normalized)

    intent = semantic_result.get("intent", "unknown")
    confidence = semantic_result.get("confidence", 0.0)
    matched_pattern = semantic_result.get("matched_pattern")

    # 5. Understanding Status
    if intent == "unknown":
        status = "needs_clarification"

    elif confidence >= 0.88:
        status = "understood"

    else:
        status = "uncertain"

    # 6. Final Result
    return {
        "original": message,
        "normalized": normalized,
        "language": language,
        "intent": intent,
        "confidence": confidence,
        "status": status,
        "matched_pattern": matched_pattern
    }