import cv2
import numpy as np
import traceback
from face_mesh import FaceMeshDetector

with open("log_test_new_api.txt", "w") as f:
    try:
        f.write("Initializing FaceMeshDetector...\n")
        detector = FaceMeshDetector()
        f.write("FaceMeshDetector initialized.\n")
        
        # Create a dummy black image
        img = np.zeros((480, 640, 3), dtype=np.uint8)
        cv2.rectangle(img, (200, 200), (400, 400), (255, 255, 255), -1) # Draw a white square to simulate "face" roughly (won't be detected but code runs)
        
        f.write("Processing frame...\n")
        img_res, faces = detector.find_face_mesh(img, draw=True)
        f.write(f"Processed frame. Faces found: {len(faces)}\n")
        f.write("Success!\n")
        
    except Exception:
        f.write(traceback.format_exc())
