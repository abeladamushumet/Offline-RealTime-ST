from audio.audio_queue import AudioQueue


def test_audio_queue():
    q = AudioQueue()
    q.put(b"data")
    assert q.get() == b"data"
