
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

import sounddevice as sd
import soundfile as sf
import numpy as np

from input.voice_input import process_audio

SAMPLE_RATE = 16000
DURATION = 5
MIC_DEVICE = 8

print("\n========== MADDY VOICE TEST ==========")
print("Microphone:", sd.query_devices(MIC_DEVICE)["name"])
print("Speak now for 5 seconds...")

audio = sd.rec(
    int(DURATION * SAMPLE_RATE),
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype="float32",
    device=MIC_DEVICE
)

sd.wait()

audio = np.squeeze(audio)

audio_path = BACKEND_DIR / "maddy_test.wav"

sf.write(str(audio_path), audio, SAMPLE_RATE)

print("\nAudio recorded successfully.")
print("MADDY is recognizing your voice...")

try:
    result = process_audio(
        audio_data=audio_path.read_bytes(),
        filename="maddy_test.wav",
        language=None
    )

    print("\n========== RESULT ==========")
    print("Recognized Text:", result["text"])
    print("Detected Language:", result["language"])
    print("Confidence:", result["language_probability"])
    print("============================")

finally:
    audio_path.unlink(missing_ok=True)
