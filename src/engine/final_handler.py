from src.logging.stt_logger import log_transcript

class FinalHandler:
    """
    Manages final transcripts after a complete sentence or audio segment.
    """

    def __init__(self):
        self.final_text = ""

    def process_final(self, text: str, session_id: str = None) -> str:
        """
        Process the final transcript: store, display, and log it.

        Args:
            text (str): The recognized final text
            session_id (str, optional): Session identifier for logging

        Returns:
            str: The final text
        """
        self.final_text = text

        # Print to console
        print("[FINAL]", self.final_text)

        # Log the final transcript with timestamp
        log_transcript(self.final_text, session_id=session_id)

        return self.final_text

    def clear(self):
        """
        Clear the stored final text (for next session or segment)
        """
        self.final_text = ""