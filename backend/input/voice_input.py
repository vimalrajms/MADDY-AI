import os
import tempfile

from pathlib import Path
from voice.speech_to_text import transcribe_audio


ALLOWED_FORMATS = {
    ".wav",
    ".mp3",
    ".m4a",
    ".webm",
    ".ogg",
    ".flac"
}

MAX_AUDIO_SIZE = 15 * 1024 * 1024


def process_audio(audio_data: bytes, filename: str, language=None):

    if not audio_data:
        raise ValueError("Audio data is empty.")

    if len(audio_data) > MAX_AUDIO_SIZE:
        raise ValueError("Audio file is too large. Maximum size is 15 MB.")

    extension = Path(filename).suffix.lower()

    if extension not in ALLOWED_FORMATS:
        raise ValueError("Unsupported audio format.")

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=extension,
            delete=False
        ) as temp_file:

            temp_file.write(audio_data)
            temp_path = temp_file.name

        result = transcribe_audio(
            temp_path,
            language=language
        )

        return {
            "success": True,
            "text": result["text"],
            "language": result["language"],
            "language_probability": result["language_probability"]
        }

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)