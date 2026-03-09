"""
src/audio/audio_queue.py

Thread-safe queue for streaming audio chunks.
"""

import queue

class AudioQueue:
    """
    Manages a thread-safe queue for audio chunks.
    """

    def __init__(self, maxsize=0):
        """
        Args:
            maxsize (int): Maximum number of chunks in queue.
                           0 means infinite.
        """
        self.queue = queue.Queue(maxsize=maxsize)

    def push(self, chunk):
        """
        Add a new audio chunk to the queue.
        """
        self.queue.put(chunk)

    def pop(self):
        """
        Retrieve the next audio chunk from the queue.
        Blocks until a chunk is available.
        """
        return self.queue.get()

    def empty(self):
        """
        Check if the queue is empty.
        """
        return self.queue.empty()

    def clear(self):
        """
        Remove all remaining items from the queue.
        """
        while not self.queue.empty():
            self.queue.get()