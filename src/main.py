"""
src/main.py

Entry point for Offline Real-Time Urdu STT System.
"""

from src.session.controller import SessionController
import time

def main():
    # Create a session controller
    session = SessionController(session_id="main_session")

    try:
        # Start real-time STT session
        session.start_session()
        print("[INFO] Listening... Speak into the microphone.")

        # Run until user interrupts (CTRL+C) or fixed duration
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\n[INFO] KeyboardInterrupt detected. Stopping session...")
        session.stop_session()

    except Exception as e:
        print(f"[ERROR] Exception occurred: {e}")
        session.stop_session()

if __name__ == "__main__":
    main()