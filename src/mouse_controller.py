import pyautogui

class MouseController:
    def __init__(self):
        pyautogui.FAILSAFE = False
        self.screen_w, self.screen_h = pyautogui.size()

    def move_to(self, x, y):
        try:
            # Clamp to screen size to prevent errors
            x = max(0, min(x, self.screen_w - 1))
            y = max(0, min(y, self.screen_h - 1))
            pyautogui.moveTo(x, y)
        except Exception as e:
            print(f"Error moving mouse: {e}")

    def left_click(self):
        pyautogui.click()

    def right_click(self):
        pyautogui.rightClick()
    
    def double_click(self):
        pyautogui.doubleClick()

    def drag(self, start=False):
        if start:
            pyautogui.mouseDown()
        else:
            pyautogui.mouseUp()
            
    def scroll(self, amount):
        pyautogui.scroll(amount)
