import traceback

with open("log_tasks.txt", "w") as f:
    try:
        import mediapipe as mp
        f.write(f"MediaPipe Version: {mp.__version__}\n")
        
        try:
            from mediapipe.tasks import python
            from mediapipe.tasks.python import vision
            f.write("Successfully imported mediapipe.tasks.python.vision\n")
            
            FaceLandmarker = vision.FaceLandmarker
            FaceLandmarkerOptions = vision.FaceLandmarkerOptions
            f.write("Successfully found FaceLandmarker\n")
            
        except ImportError as ie:
            f.write(f"Import Error in tasks: {ie}\n")
            
    except Exception:
        f.write(traceback.format_exc())
