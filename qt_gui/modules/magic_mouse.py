import pyautogui
import random
from pynput import mouse


class MagicMouse:
    def __init__(self, ) -> None:
        self.listner = None

    
    def on_click(self, x, y, button, pressed):
        if pressed:
            # Get screen size
            screen_width, screen_height = pyautogui.size()
            # get random coordinates
            rand_x = random.randint(0, screen_width - 1)
            rand_y = random.randint(0, screen_height - 1)

            pyautogui.moveTo(rand_x, rand_y, 0.2)
    
    def start(self):
        if self.listner is None:
            self.listner = mouse.Listener(on_click=self.on_click)
            self.listner.start()
    
    def stop(self):
        if self.listner is not None:
            self.listner.stop()
            self.listner = None


   
  