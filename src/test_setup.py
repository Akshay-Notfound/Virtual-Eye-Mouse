import sys
import traceback

with open("log.txt", "w") as f:
    try:
        f.write(f"Python Version: {sys.version}\n")
        import mediapipe as mp
        f.write(f"MediaPipe File: {mp.__file__}\n")
        f.write(f"MediaPipe Dir: {dir(mp)}\n")
        if hasattr(mp, 'solutions'):
            f.write("mp.solutions found!\n")
        else:
            f.write("mp.solutions NOT found!\n")
    except Exception:
        f.write(traceback.format_exc())
