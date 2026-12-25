import os
from faster_whisper import WhisperModel

MODEL_SIZE = os.getenv("MADDY_WHISPER_MODEL", "tiny")
DEVICE = os.getenv("MADDY_WHISPER_DEVICE", "cpu")
COMPUTE_TYPE = os.getenv("MADDY_WHISPER_COMPUTE", "int8")

model = None


def get_model():
    global model

    if model is None:
        print("MADDY: Loading speech recognition model...")

        model = WhisperModel(
            MODEL_SIZE,
            device=DEVICE,
            compute_type=COMPUTE_TYPE,
            cpu_threads=2,
            num_workers=1
        )

        print("MADDY: Speech recognition ready.")

    return model


def transcribe_audio(audio_path, language=None):
    if not os.path.isfile(audio_path):
        raise FileNotFoundError("Audio file not found.")

    speech_model = get_model()

    segments, info = speech_model.transcribe(
        audio_path,
        language=language,
        beam_size=1,
        vad_filter=True
    )

    text_parts = []

    for segment in segments:
        text_parts.append(segment.text.strip())

    return {
        "text": " ".join(text_parts).strip(),
        "language": info.language,
        "language_probability": info.language_probability
    }