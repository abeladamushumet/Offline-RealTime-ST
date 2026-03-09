# Offline Real-Time Speech-to-Text System

A modular, offline real-time Speech-to-Text (STT) system built with OpenAI Whisper, designed for Urdu language transcription with live partial results, session management, and comprehensive logging.

## Features

- **Real-Time Audio Streaming**: Captures microphone input using PyAudio with configurable chunk sizes
- **Live Partial Transcription**: Displays intermediate transcription results as you speak
- **Final Transcript Processing**: Handles complete sentences with automatic logging
- **Session Management**: Full session lifecycle control with unique session IDs
- **Thread-Safe Audio Queue**: Efficient audio chunk processing with queue management
- **Comprehensive Logging**: Timestamped transcripts saved to log files
- **Modular Architecture**: Clean separation of concerns across audio, engine, session, and logging modules
- **Configurable Settings**: Centralized configuration for model, audio, and processing parameters
- **Test Suite**: Unit tests for core components

## Architecture

```
Offline-RealTime-ST/
├── data/                    # Sample audio files
│   └── sample_urdu.wav
├── logs/                    # Transcript logs
│   └── stt_log.txt
├── src/
│   ├── audio/              # Audio capture and queue management
│   │   ├── audio_stream.py    # PyAudio microphone streaming
│   │   ├── audio_queue.py     # Thread-safe audio chunk queue
│   │   └── __init__.py
│   ├── engine/             # Whisper model and recognition
│   │   ├── model_loader.py    # Whisper model initialization
│   │   ├── recognizer.py      # Chunk-based transcription
│   │   ├── partial_manager.py # Live partial result handling
│   │   ├── final_handler.py   # Final transcript processing
│   │   └── __init__.py
│   ├── session/            # Session lifecycle management
│   │   ├── controller.py      # Main session orchestration
│   │   └── __init__.py
│   ├── logging/            # Transcript logging
│   │   ├── stt_logger.py      # Timestamped log writer
│   │   └── __init__.py
│   ├── config.py           # Centralized configuration
│   ├── main.py             # Application entry point
│   └── __init__.py
├── tests/                   # Unit tests
│   ├── test_audio_stream.py
│   ├── test_model_loader.py
│   ├── test_recognizer.py
│   ├── test_sample_audio.py
│   └── __init__.py
├── requirements.txt         # Python dependencies
├── LICENSE
└── README.md
```

## Requirements

- Python 3.8+
- PyAudio
- OpenAI Whisper
- PyTorch
- NumPy


## Installation

1. Clone the repository:
```bash
git clone https://github.com/abeladamushumet/Offline-RealTime-ST.git
cd Offline-RealTime-ST
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Ensure FFmpeg is installed (required by Whisper):
```bash
# Windows (using Chocolatey)
choco install ffmpeg

# Or download from https://ffmpeg.org/download.html
```

## Configuration

Edit `src/config.py` to customize:

- **Model Settings**: Whisper model size (tiny, base, small, medium, large)
- **Language**: Target language code (default: "ur" for Urdu)
- **Audio Settings**: Sample rate, chunk size, buffer settings
- **Processing**: Queue size, partial results, delays
- **Logging**: Log file path, console output options

## Usage

### Basic Usage

Run the main application:
```bash
python -m src.main
```

The system will:
1. Load the Whisper model
2. Start capturing microphone audio
3. Display partial transcriptions in real-time
4. Log final transcripts to `logs/stt_log.txt`
5. Continue until interrupted (Ctrl+C)

### Programmatic Usage

```python
from src.session.controller import SessionController

# Create a session
session = SessionController(session_id="my_session")

# Start listening
session.start_session()

# ... do other work ...

# Stop when done
session.stop_session()
```

## Testing

Run the test suite:
```bash
pytest tests/
```

Available tests:
- `test_audio_stream.py`: Audio streaming functionality
- `test_model_loader.py`: Whisper model loading
- `test_recognizer.py`: Transcription engine
- `test_sample_audio.py`: Sample audio file processing

## Output

### Console Output
- `[PARTIAL]`: Live transcription updates
- `[FINAL]`: Complete sentence transcriptions
- `[LOGGED]`: Confirmation of logged transcripts

### Log Files
Transcripts are saved to `logs/stt_log.txt` with format:
```
[2026-03-10 14:30:45] [Session: main_session] Transcribed text here
```

## How It Works

1. **Audio Capture**: `AudioStream` captures microphone input in chunks via PyAudio callback
2. **Queue Management**: Audio chunks are pushed to thread-safe `AudioQueue`
3. **Background Processing**: `SessionController` runs a background thread that:
   - Pops chunks from the queue
   - Sends them to Whisper via `Recognizer`
   - Updates partial results through `PartialManager`
   - Processes final transcripts with `FinalHandler`
4. **Logging**: Final transcripts are timestamped and logged via `stt_logger`

## Customization

### Change Whisper Model
Edit `src/config.py`:
```python
MODEL_NAME = "tiny"  # Options: tiny, base, small, medium, large
```

### Change Language
```python
LANGUAGE = "ur"  
```

### Adjust Chunk Duration
```python
CHUNK_DURATION = 3  # Process 3 seconds of audio per chunk
```

