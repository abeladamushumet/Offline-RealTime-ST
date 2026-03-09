"""
src/audio/audio_stream.py

Captures microphone audio in real-time and pushes chunks into AudioQueue.
"""

import pyaudio
import numpy as np
from src.audio.audio_queue import AudioQueue
from src.config import SAMPLE_RATE, CHUNK_SIZE

class AudioStream:
    """
    Microphone streaming class.
    """

    def __init__(self, audio_queue: AudioQueue):
        self.audio_queue = audio_queue
        self.pyaudio_instance = pyaudio.PyAudio()
        self.stream = None
        self.listening = False

    def _callback(self, in_data, frame_count, time_info, status):
        """
        PyAudio callback to push audio chunks to queue.
        """
        audio_chunk = np.frombuffer(in_data, dtype=np.int16).astype(np.float32) / 32768.0
        self.audio_queue.push(audio_chunk)
        return (None, pyaudio.paContinue)

    def start_stream(self):
        """
        Start the microphone stream.
        """
        if self.listening:
            print("[INFO] Audio stream already running.")
            return

        self.stream = self.pyaudio_instance.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=SAMPLE_RATE,
            input=True,
            frames_per_buffer=CHUNK_SIZE,
            stream_callback=self._callback
        )

        self.stream.start_stream()
        self.listening = True
        print("[INFO] Audio stream started...")

    def stop_stream(self):
        """
        Stop the microphone stream.
        """
        if not self.listening:
            print("[INFO] Audio stream is not running.")
            return

        self.stream.stop_stream()
        self.stream.close()
        self.listening = False
        print("[INFO] Audio stream stopped.")

    def terminate(self):
        """
        Terminate PyAudio instance.
        """
        self.pyaudio_instance.terminate()
        print("[INFO] PyAudio terminated.")