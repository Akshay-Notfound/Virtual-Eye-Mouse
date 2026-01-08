import cv2
import time
import numpy as np
from camera import CameraStream
from face_mesh import FaceMeshDetector
from blink_detector import BlinkDetector
from gaze_mapper import GazeMapper
from mouse_controller import MouseController
from utils import calculate_ear

def main():
    # Initialize modules
    cam = CameraStream().start()
    detector = FaceMeshDetector(max_num_faces=1)
    blink_detector = BlinkDetector()
    mouse = MouseController()
    
    # Wait for camera to warm up
    time.sleep(1.0)
    
    # Screen size for gaze mapper
    screen_w, screen_h = mouse.screen_w, mouse.screen_h
    # Initialize GazeMapper with higher sensitivity for head movement
    # Using a central box of the screen (e.g., 20% to 80%)
    # Moving head outside this box hits the edge of screen
    # For head tracking, let's try 0.4 to 0.6 (very sensitive) or 0.3 to 0.7 (standard)
    # Let's start with 0.4 - 0.6 to minimize needed head movement
    gaze_mapper = GazeMapper(screen_w, screen_h, x_min=0.4, x_max=0.6, y_min=0.4, y_max=0.6)
    
    # Indices for eye landmarks (from MediaPipe holistic/face mesh)
    # Refined landmarks:
    # Left eye: 33, 160, 158, 133, 153, 144
    # Right eye: 362, 385, 387, 263, 373, 380
    LEFT_EYE = [33, 160, 158, 133, 153, 144]
    RIGHT_EYE = [362, 385, 387, 263, 373, 380]
    
    # Nose Tip for Head Tracking (Landmark 1)
    NOSE_TIP = 1

    print("System Started. Press 'q' to quit.")

    try:
        while True:
            frame = cam.read()
            if frame is None:
                continue

            frame = cv2.flip(frame, 1) # Mirror view
            h, w, _ = frame.shape
            
            # Detect Face Mesh
            # We don't utilize the returned processed image to save some processing if we draw manually or just debug overlays
            # But the class modifies a copy or draws on it? Let's check `face_mesh.py`. 
            # It returns `img, faces` where faces is list of [x,y] coordinates.
            frame_debug, faces = detector.find_face_mesh(frame, draw=True)
            
            if faces:
                face = faces[0]
                
                # Extract Eye Landmarks for BLINKING
                left_eye_pts = [face[p] for p in LEFT_EYE]
                right_eye_pts = [face[p] for p in RIGHT_EYE]
                
                # Calculate EAR
                left_ear = calculate_ear(left_eye_pts)
                right_ear = calculate_ear(right_eye_pts)
                avg_ear = (left_ear + right_ear) / 2.0
                
                # Blink Detection
                action = blink_detector.detect(avg_ear)
                
                # Handle Actions
                if action == "single":
                    print("Action: Single Blink -> Left Click")
                    mouse.left_click()
                elif action == "double":
                    print("Action: Double Blink -> Right Click")
                    mouse.right_click()
                elif action == "long":
                    print("Action: Long Blink -> Scroll/Drag (Not fully implemented toggle)")
                    # mouse.drag(start=True) 
                
                # --- HEAD TRACKING LOGIC ---
                # Use Nose Tip (Landmark 1)
                nose_pt = face[NOSE_TIP]
                
                # Normalize nose position (0.0 to 1.0)
                # x increases left to right, y increases top to bottom
                nose_x_norm = nose_pt[0] / w
                nose_y_norm = nose_pt[1] / h
                
                # Map to Screen
                # GazeMapper handles clamping and mapping
                screen_x, screen_y = gaze_mapper.map_to_screen(nose_x_norm, nose_y_norm)
                smooth_x, smooth_y = gaze_mapper.smooth_cursor(screen_x, screen_y)
                
                # Move Mouse (only if eyes are open to avoid dragging while blinking - optional)
                # For head tracking, we can move even if blinking, but maybe better to pause during clicks?
                # Let's keep moving.
                mouse.move_to(smooth_x, smooth_y)

                # Debug Info
                cv2.putText(frame_debug, f"EAR: {avg_ear:.2f}", (30, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                cv2.putText(frame_debug, f"Blink: {action if action else 'None'}", (30, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                cv2.putText(frame_debug, f"Head: ({nose_x_norm:.2f}, {nose_y_norm:.2f})", (30, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
                
                # Draw Box for Head "Safe Zone" visual feedback
                # x_min/max are 0.4/0.6. convert to pixels
                box_x1 = int(gaze_mapper.x_min * w)
                box_y1 = int(gaze_mapper.y_min * h)
                box_x2 = int(gaze_mapper.x_max * w)
                box_y2 = int(gaze_mapper.y_max * h)
                cv2.rectangle(frame_debug, (box_x1, box_y1), (box_x2, box_y2), (0, 255, 255), 1)

            cv2.imshow("Virtual Eye Mouse", frame_debug)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except Exception as e:
        error_msg = f"An error occurred: {e}"
        print(error_msg)
        with open("error_log.txt", "w") as f:
            f.write(error_msg + "\n")
            import traceback
            f.write(traceback.format_exc())
    finally:
        if 'cam' in locals():
            cam.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
