import numpy as np

class GazeMapper:
    def __init__(self, screen_w, screen_h, x_min=0.3, x_max=0.7, y_min=0.3, y_max=0.7):
        self.screen_w = screen_w
        self.screen_h = screen_h
        
        # Calibration / Sensitivity factors
        # These define the 'active' region of the eye movement that maps to the full screen
        # Values are normalized relative to eye width/height
        self.x_min = x_min
        self.x_max = x_max
        self.y_min = y_min
        self.y_max = y_max
        
        # Smoothing
        self.prev_x, self.prev_y = 0, 0
        self.smoothing_factor = 0.2 # 0.0 to 1.0. Lower is smoother but more lag.

    def map_to_screen(self, relative_x, relative_y):
        """
        Maps normalized eye coordinates (0.0 to 1.0) to screen coordinates.
        relative_x: 0.0 (left) to 1.0 (right) of the iris position within the eye.
        relative_y: 0.0 (top) to 1.0 (bottom)
        """
        
        # Clamp input to the defined active region to avoid edge jitters
        # and allow user to reach edges comfortably
        clamped_x = max(self.x_min, min(relative_x, self.x_max))
        clamped_y = max(self.y_min, min(relative_y, self.y_max))
        
        # Normalize strictly to 0.0 - 1.0 based on active region
        norm_x = (clamped_x - self.x_min) / (self.x_max - self.x_min)
        norm_y = (clamped_y - self.y_min) / (self.y_max - self.y_min)
        
        # Map to screen dimensions
        screen_x = int(norm_x * self.screen_w)
        screen_y = int(norm_y * self.screen_h)
        
        return screen_x, screen_y

    def smooth_cursor(self, target_x, target_y):
        """
        Applies Exponential Moving Average (EMA) smoothing.
        """
        smooth_x = self.prev_x + (target_x - self.prev_x) * self.smoothing_factor
        smooth_y = self.prev_y + (target_y - self.prev_y) * self.smoothing_factor
        
        self.prev_x, self.prev_y = smooth_x, smooth_y
        
        return int(smooth_x), int(smooth_y)
