# Virtual Eye Mouse

A Python-based assistive technology system that allows users to control the mouse cursor and perform clicks using eye gaze and eyelid movements. This project leverages Computer Vision (OpenCV, MediaPipe) to track facial landmarks in real-time.

## Features

- **Hands-Free Control**: Move cursor with eye gaze.
- **Blink Actions**:
  - **Single Blink**: Left Click
  - **Double Blink**: Right Click
  - **Long Blink (1s+)**: Scroll / Drag (toggle)
- **Real-Time Performance**: Optimized for standard webcams.
- **Visual Feedback**: On-screen debug info for EAR and Gaze.

## Installation

1. Clone the repository or download the source.
2. Install dependencies:

    ```bash
    pip install -r requirements.txt
    ```

3. Run the application:

    ```bash
    python src/main.py
    ```

## System Architecture

The system is modularized into several components:

1. **Camera Input (`camera.py`)**: Captures high-frame-rate video from the webcam in a separate thread to prevent I/O blocking.
2. **Face Mesh (`face_mesh.py`)**: Uses MediaPipe to detect 478 3D facial landmarks. Extracts eye and iris points.
3. **EAR Logic (`utils.py`)**: Calculates the Eye Aspect Ratio (EAR) to determine eye openness.
4. **Blink Detector (`blink_detector.py`)**: Analyzes EAR over time to classify gestures (Single, Double, Long blinks).
5. **Gaze Mapper (`gaze_mapper.py`)**: Maps the relative position of the iris within the eye to screen coordinates. Applies smoothing (EMA) to reduce cursor jitter.
6. **Mouse Controller (`mouse_controller.py`)**: Interfaces with the OS to move the cursor and simulate clicks using `pyautogui`.

### Flowchart

```mermaid
graph TD
    A[Start] --> B[Capture Frame]
    B --> C{Face Detected?}
    C -- No --> B
    C -- Yes --> D[Extract Eye Landmarks]
    D --> E[Calculate EAR & Iris Position]
    E --> F{Blink Detected?}
    F -- Single --> G[Left Click]
    F -- Double --> H[Right Click]
    F -- Long --> I[Scroll/mode toggle]
    F -- None --> J[Map Gaze to Screen]
    J --> K[Smooth Coordinates]
    K --> L[Move Mouse]
    L --> B
```

## Mathematical Concepts

### Eye Aspect Ratio (EAR)

EAR is a scalar value representing the openness of the eye.
$$ EAR = \frac{||p_2 - p_6|| + ||p_3 - p_5||}{2 ||p_1 - p_4||} $$
Where $p_1 \dots p_6$ are the 2D landmark points of the eye.

- **Open Eye**: EAR > Threshold (approx 0.25)
- **Closed Eye**: EAR < Threshold

### Gaze Mapping

We calculate the relative position $(x_{rel}, y_{rel})$ of the iris center within the bounding box defined by the eye corners and eyelids.
$$ X_{screen} = \text{Screen}_W \times \text{clamp}(X_{rel}) $$
Smoothing is applied: $X_{new} = \alpha X_{raw} + (1-\alpha)X_{prev}$

## Dependencies

- Python 3.x
- OpenCV (`opencv-python`)
- MediaPipe (`mediapipe`)
- NumPy (`numpy`)
- PyAutoGUI (`pyautogui`)
