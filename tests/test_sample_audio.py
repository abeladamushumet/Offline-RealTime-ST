import numpy as np
import librosa
import soundfile as sf
from src.engine.model_loader import load_model
from src.engine.recognizer import Recognizer
from src.config import SAMPLE_AUDIO_PATH, SAMPLE_RATE

def main():
    # Load Whisper model
    model = load_model()
    recognizer = Recognizer(model)

    # Load audio (any SR)
    audio, sr = sf.read(SAMPLE_AUDIO_PATH)
    print(f"[INFO] Loaded audio {SAMPLE_AUDIO_PATH} at {sr} Hz, dtype={audio.dtype}")

    # Convert to float32
    audio = audio.astype(np.float32)

    # Resample to Whisper's expected 16kHz
    if sr != SAMPLE_RATE:
        audio = librosa.resample(audio, orig_sr=sr, target_sr=SAMPLE_RATE)
        print(f"[INFO] Resampled audio to {SAMPLE_RATE} Hz")

    # Transcribe
    partial, final = recognizer.transcribe_chunk(audio, verbose=True)
    print("\n=== Final Transcript ===")
    print(final)

if __name__ == "__main__":
    main()