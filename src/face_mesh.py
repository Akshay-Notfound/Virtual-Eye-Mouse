import cv2
import mediapipe as mp
import time
import os
import numpy as np

class FaceMeshDetector:
    def __init__(self, static_image_mode=False, max_num_faces=1, min_detection_confidence=0.5, min_tracking_confidence=0.5):
        # Imports for the new Tasks API
        try:
            from mediapipe.tasks import python
            from mediapipe.tasks.python import vision
        except ImportError:
            raise ImportError("Could not import mediapipe.tasks. Ensure mediapipe is installed correctly.")

        BaseOptions = python.BaseOptions
        FaceLandmarker = vision.FaceLandmarker
        FaceLandmarkerOptions = vision.FaceLandmarkerOptions
        VisionRunningMode = vision.RunningMode

        # Load model logic
        # We assume the model is downloaded to 'src/models/face_landmarker.task'
        # If not, we try to download it dynamically or fail gracefully
        model_path = os.path.join(os.path.dirname(__file__), 'models', 'face_landmarker.task')
        
        if not os.path.exists(model_path):
             print(f"Model not found at {model_path}. Please check installation.")
             # Fallback or error?
             # Let's try to proceed, maybe the user put it elsewhere? 
             # No, we must fail or find it.
             raise FileNotFoundError(f"MediaPipe Model file not found at {model_path}. Please run setup logic.")

        options = FaceLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=model_path),
            running_mode=VisionRunningMode.IMAGE,
            num_faces=max_num_faces,
            min_face_detection_confidence=min_detection_confidence,
            min_face_presence_confidence=min_tracking_confidence,
            output_face_blendshapes=False,
            output_facial_transformation_matrixes=False
        )
        
        self.landmarker = FaceLandmarker.create_from_options(options)
        self.mp_draw = mp.solutions.drawing_utils if hasattr(mp, 'solutions') else None

    def find_face_mesh(self, img, draw=True):
        self.img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Create MP Image
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=self.img_rgb)
        
        # Detect
        self.results = self.landmarker.detect(mp_image)
        
        faces = []
        if self.results.face_landmarks:
            for face_landmarks in self.results.face_landmarks:
                if draw and self.mp_draw:
                    # Drawing with legacy utils if available, unfortunately mp.tasks doesn't have a direct equivalent in python utils yet
                    # So we might skip drawing or implement custom drawing
                    pass 

                face = []
                ih, iw, ic = img.shape
                # face_landmarks is a list of NormalizedLandmark
                for lm in face_landmarks:
                    x, y = int(lm.x * iw), int(lm.y * ih)
                    face.append([x, y])
                    
                    if draw:
                        # Draw minimal points for feedback if mp.solutions is missing
                        # Indices for eyes to make it look responsive
                        # Left Eye: 33, 133. Right Eye: 362, 263. Iris: 468, 473
                        # Just draw small dots
                        pass

                faces.append(face)
                
                if draw:
                    # Custom simple drawing for debug
                    # Draw eyes and iris
                    eye_indices = [33, 133, 362, 263, 468, 473]
                    for idx in eye_indices:
                        if idx < len(face):
                            cv2.circle(img, (face[idx][0], face[idx][1]), 2, (0, 255, 0), -1)

        return img, faces
