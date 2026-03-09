"""
recognizer.py

Handles chunk-based recognition using Whisper.
Supports partial and final transcripts.
"""

import whisper
from src.config import LANGUAGE, TASK, ENABLE_PARTIAL_RESULTS

class Recognizer:
    def __init__(self, model: whisper.Whisper):
        """
        Initialize the recognizer with a loaded Whisper model.
        """
        self.model = model

    def transcribe_chunk(self, audio_chunk, verbose=False):
        """
        Transcribe a single audio chunk.

        Args:
            audio_chunk (numpy array): Audio data (16kHz mono)
            verbose (bool): Print results if True

        Returns:
            partial_text (str): partial transcript (for live display)
            final_text (str): final transcript (if chunk ends a sentence)
        """
        if audio_chunk is None or len(audio_chunk) == 0:
            return "", ""

        partial_text = ""
        final_text = ""

        try:
            result = self.model.transcribe(
                audio_chunk,
                language=LANGUAGE,
                task=TASK
            )
            final_text = result.get("text", "").strip()
            if final_text:
                partial_text = final_text

            if verbose:
                print(f"[Recognizer] Chunk transcription: {final_text}")

        except Exception as e:
            print(f"[ERROR] Whisper failed on chunk: {e}")

        # Always return two strings
        return partial_text, final_text

    def transcribe_stream(self, audio_chunks, verbose=False):
        """
        Process multiple audio chunks sequentially (streaming simulation).

        Args:
            audio_chunks (list): list of audio numpy arrays
            verbose (bool): print partial results

        Returns:
            final_text (str): concatenated transcript
        """
        final_text = ""

        for i, chunk in enumerate(audio_chunks):
            partial, final = self.transcribe_chunk(chunk, verbose=verbose)
            
            if ENABLE_PARTIAL_RESULTS and verbose:
                print(f"[Partial {i+1}] {partial}")
            
            final_text += final + " "

        return final_text.strip()