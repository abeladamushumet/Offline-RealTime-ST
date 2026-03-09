class PartialManager:
    def __init__(self):
        self.current = ""

    def update(self, partial: str):
        self.current = partial

    def get(self) -> str:
        return self.current
"""
src/engine/partial_manager.py

Handles live partial transcripts for real-time display.
"""

class PartialManager:
    """
    Manages partial transcription updates during streaming recognition.
    """

    def __init__(self):
        self.current_partial = ""

    def update_partial(self, new_partial: str) -> str:
        """
        Update the partial transcript if it has changed.

        Args:
            new_partial (str): New partial text from recognizer

        Returns:
            str: Updated partial text (empty string if unchanged)
        """
        if new_partial != self.current_partial:
            self.current_partial = new_partial
            return self.current_partial
        return ""  # No change

    def clear(self):
        """
        Clear the current partial transcript, e.g., after final sentence is processed.
        """
        self.current_partial = ""