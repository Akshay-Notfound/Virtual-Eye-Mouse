import math
import numpy as np

def euclidean_distance(point1, point2):
    x1, y1 = point1
    x2, y2 = point2
    distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return distance

def calculate_ear(eye_points):
    """
    Calculates the Eye Aspect Ratio (EAR).
    eye_points: list of 6 (x, y) coordinates for the eye.
    """
    # Vertical distances
    A = euclidean_distance(eye_points[1], eye_points[5])
    B = euclidean_distance(eye_points[2], eye_points[4])
    
    # Horizontal distance
    C = euclidean_distance(eye_points[0], eye_points[3])
    
    if C == 0:
        return 0.0

    ear = (A + B) / (2.0 * C)
    return ear
