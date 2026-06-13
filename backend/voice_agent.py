import subprocess
import sys
import queue
import threading

# A thread-safe queue for messages to be spoken
_speech_queue = queue.Queue()

def _speech_worker():
    while True:
        message = _speech_queue.get()
        if message is None:
            break
        try:
            # Run pyttsx3 in an isolated subprocess to prevent SAPI5 COM threading deadlocks/hangs
            code = f"""
import pyttsx3
try:
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say({repr(message)})
    engine.runAndWait()
    engine.stop()
except Exception as e:
    import sys
    sys.exit(1)
"""
            # Run the command and wait for it to finish speaking (blocking the worker thread, not the main GUI/Camera thread)
            subprocess.run([sys.executable, "-c", code], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception as e:
            print(f"Speech error: {e}")
        finally:
            _speech_queue.task_done()

# Start the worker thread in the background
_worker_thread = threading.Thread(target=_speech_worker, daemon=True)
_worker_thread.start()

def speak(message):
    """
    Queue a message to be spoken in the background.
    This prevents blocking the main camera loop.
    """
    _speech_queue.put(message)