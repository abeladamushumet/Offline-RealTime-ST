"""
src/logging/stt_logger.py

Logs recognized transcripts with timestamps.
"""

import os
from datetime import datetime

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "stt_log.txt")

def log_transcript(text: str, session_id: str = None):
    """
    Append a transcript entry to the log file with timestamp.

    Args:
        text (str): Recognized text to log
        session_id (str, optional): Identifier for the session
    """
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}]"
    if session_id:
        entry += f" [Session: {session_id}]"
    entry += f" {text}\n"

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(entry)

    print(f"[LOGGED] {entry.strip()}")