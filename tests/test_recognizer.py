"""
tests/test_recognizer.py

Test the recognizer module using a sample Urdu WAV file.
"""

import sys
import os

# Add project root to Python path so `src` can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import soundfile as sf
import numpy as np
from src.engine.model_loader import load_model
from src.engine.recognizer import Recognizer
from src.config import SAMPLE_AUDIO_PATH, ENABLE_PARTIAL_RESULTS

def main():
    print("[TEST] Starting recognizer test...")

    # 1️⃣ Load Whisper model
    model = load_model()

    # 2️⃣ Load WAV audio
    if not os.path.exists(SAMPLE_AUDIO_PATH):
        raise FileNotFoundError(f"Sample audio not found: {SAMPLE_AUDIO_PATH}")

    audio, sr = sf.read(SAMPLE_AUDIO_PATH)

    # Resample to 16kHz if needed
    if sr != 16000:
        import librosa
        audio = librosa.resample(audio, orig_sr=sr, target_sr=16000)
        print(f"[INFO] Audio resampled from {sr}Hz to 16000Hz")

    # Convert to float32 (required by Whisper)
    audio = audio.astype(np.float32)

    # 3️⃣ Initialize Recognizer
    recognizer = Recognizer(model)

    # 4️⃣ Transcribe single chunk (Phase 1 test)
    text = recognizer.transcribe_chunk(audio, verbose=True)

    print("\n[TEST] Final transcription:")
    print(text)


if __name__ == "__main__":
    main()