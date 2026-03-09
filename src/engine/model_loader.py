import whisper
from src.config import MODEL_NAME

def load_model():
    """
    Load Whisper model based on configuration.

    Returns:
        model: Whisper model instance
    """
    print(f"[INFO] Loading Whisper model: {MODEL_NAME}")

    try:
        model = whisper.load_model(MODEL_NAME)
        print("[INFO] Whisper model loaded successfully.")
        return model

    except Exception as e:
        print("[ERROR] Failed to load Whisper model.")
        print(e)
        raise