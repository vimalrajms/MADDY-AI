import serial
import numpy as np
import wave
import tempfile
import os
import time
from collections import deque
from faster_whisper import WhisperModel

PORT = "COM3"
BAUD = 921600
SAMPLE_RATE = 16000

print("Loading MADDY speech model...")

model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)

print("Connecting to ESP32...")

ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)
ser.reset_input_buffer()

print("MADDY VOICE TEST READY")
print("Keep silent for 2 seconds for calibration.")

def get_rms(samples):
    return float(np.sqrt(
        np.mean(samples.astype(np.float32) ** 2)
    ))

def recognize_audio(audio):
    temp_path = None

    try:
        audio = np.asarray(audio, dtype=np.int16)

        with tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        ) as f:
            temp_path = f.name

        with wave.open(temp_path, "wb") as wav:
            wav.setnchannels(1)
            wav.setsampwidth(2)
            wav.setframerate(SAMPLE_RATE)
            wav.writeframes(audio.tobytes())

        print("Recognizing English speech...")

        segments, info = model.transcribe(
            temp_path,
            language="en",
            beam_size=1,
            vad_filter=False,
            condition_on_previous_text=False
        )

        text = " ".join(
            segment.text.strip()
            for segment in segments
        ).strip()

        if text:
            print("YOU SAID:", text)

            ser.write(
                (text + "\n").encode("ascii", errors="ignore")
            )
            ser.flush()
            print("Text sent to OLED.")

        else:
            print("No speech recognized.")

    except Exception as error:
        print("Recognition error:", error)

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

try:
    # Read microphone noise level
    calibration = []

    for _ in range(32):
        raw = ser.read(2048)
        raw = raw[:len(raw) - len(raw) % 2]

        if len(raw) >= 2:
            samples = np.frombuffer(raw, dtype=np.int16)
            calibration.append(get_rms(samples))

    noise_floor = float(np.median(calibration)) if calibration else 200
    threshold = max(450, noise_floor * 2.8)

    print("Background RMS:", round(noise_floor, 2))
    print("Voice threshold:", round(threshold, 2))
    print("Speak now!")

    pre_roll = deque(maxlen=3)
    audio_buffer = []
    speaking = False
    silence_count = 0
    report_time = time.time()

    while True:
        raw = ser.read(2048)

        if len(raw) < 2:
            continue

        raw = raw[:len(raw) - len(raw) % 2]
        samples = np.frombuffer(raw, dtype=np.int16)

        rms = get_rms(samples)

        if not speaking:
            pre_roll.append(samples.copy())

            if rms > threshold:
                speaking = True
                silence_count = 0
                audio_buffer = [
                    chunk.copy() for chunk in pre_roll
                ]
                print("VOICE DETECTED!")

        else:
            audio_buffer.append(samples.copy())

            if rms < threshold * 0.65:
                silence_count += 1
            else:
                silence_count = 0

        if time.time() - report_time >= 2:
            print("Current RMS:", round(rms, 2))
            report_time = time.time()

        total_samples = sum(len(x) for x in audio_buffer)

        if speaking and (
            silence_count >= 14
            or total_samples >= 160000
        ):
            if total_samples >= 8000:
                audio = np.concatenate(audio_buffer)
                recognize_audio(audio)

                # Discard old audio accumulated during recognition
                ser.reset_input_buffer()

            audio_buffer = []
            pre_roll.clear()
            speaking = False
            silence_count = 0

except KeyboardInterrupt:
    print("MADDY voice test stopped.")

finally:
    ser.close()