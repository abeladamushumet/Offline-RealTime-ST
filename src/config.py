# -------- MODEL SETTINGS --------
MODEL_NAME = "tiny"          # Whisper model: tiny
LANGUAGE = "ur"              # Urdu language code
TASK = "transcribe"          # transcribe or translate

# -------- AUDIO SETTINGS --------
SAMPLE_RATE = 16000          # Whisper expects 16kHz audio
CHANNELS = 1                 # Mono audio
CHUNK_DURATION = 2           # seconds of audio per chunk
FRAMES_PER_BUFFER = 1024     # audio buffer size

# Add these for module compatibility
CHUNK_SIZE = FRAMES_PER_BUFFER

# -------- REAL-TIME PROCESSING --------
AUDIO_QUEUE_SIZE = 10        # max chunks waiting in queue
PROCESSING_DELAY = 0.1       # delay between chunk processing

# -------- LOGGING --------
LOG_FILE = "logs/stt_log.txt"
PRINT_TRANSCRIPTS = True

# -------- DATA --------
SAMPLE_AUDIO_PATH = "data/sample_urdu.wav"

# -------- SESSION --------
MAX_SESSION_DURATION = 600   # seconds
ENABLE_PARTIAL_RESULTS = True