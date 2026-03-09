"""
src/session/controller.py

Controls STT sessions: manages audio streaming, recognition, partial/final handling, and logging.
"""

import threading
import time
from src.audio.audio_queue import AudioQueue
from src.audio.audio_stream import AudioStream
from src.engine.model_loader import load_model
from src.engine.recognizer import Recognizer
from src.engine.partial_manager import PartialManager
from src.engine.final_handler import FinalHandler

class SessionController:
    """
    Manages a full STT session.
    """

    def __init__(self, session_id: str = None):
        self.session_id = session_id or "session_" + str(int(time.time()))
        self.audio_queue = AudioQueue()
        self.audio_stream = AudioStream(self.audio_queue)
        self.model = load_model()
        self.recognizer = Recognizer(self.model)
        self.partial_manager = PartialManager()
        self.final_handler = FinalHandler()
        self.listening = False
        self.thread = None

    def _process_audio_loop(self):
        """
        Background thread that continuously processes audio chunks.
        """
        while self.listening:
            if not self.audio_queue.empty():
                chunk = self.audio_queue.pop()

                # Transcribe chunk (partial/final)
                partial_text, final_text = self.recognizer.transcribe_chunk(chunk)

                # Handle partial text
                if partial_text:
                    updated_partial = self.partial_manager.update_partial(partial_text)
                    if updated_partial:
                        print("[PARTIAL]", updated_partial)

                # Handle final text
                if final_text:
                    self.final_handler.process_final(final_text, session_id=self.session_id)
                    self.partial_manager.clear()

            else:
                time.sleep(0.01)  # small delay for CPU efficiency

    def start_session(self):
        """
        Start audio streaming and processing thread.
        """
        if self.listening:
            print("[INFO] Session already running.")
            return

        print(f"[INFO] Starting session: {self.session_id}")
        self.audio_stream.start_stream()
        self.listening = True
        self.thread = threading.Thread(target=self._process_audio_loop, daemon=True)
        self.thread.start()

    def stop_session(self):
        """
        Stop audio streaming and processing thread.
        """
        if not self.listening:
            print("[INFO] Session is not active.")
            return

        print(f"[INFO] Stopping session: {self.session_id}")
        self.listening = False
        self.thread.join()  # wait for background processing to finish
        self.audio_stream.stop_stream()
        self.audio_stream.terminate()

        # Process remaining final transcripts if any
        if self.partial_manager.current_partial:
            self.final_handler.process_final(
                self.partial_manager.current_partial,
                session_id=self.session_id
            )
            self.partial_manager.clear()

        print(f"[INFO] Session {self.session_id} ended.")