import time
import threading
from pynput.mouse import Button, Controller
from pynput.keyboard import Listener, KeyCode

# Instellingen
delay = 0.001  # how lower this number how faster it clics
button = Button.right # you can edit this to autoclic the left mouse button
toggle_key = KeyCode(char='o') # the 'o' to power on/off

class ClickMouse(threading.Thread):
    def __init__(self, delay, button):
        super(ClickMouse, self).__init__()
        self.delay = delay
        self.button = button
        self.running = False
        self.program_running = True

    def start_clicking(self):
        self.running = True

    def stop_clicking(self):
        self.running = False

    def exit(self):
        self.stop_clicking()
        self.program_running = False

    def run(self):
        while self.program_running:
            while self.running:
                mouse.click(self.button)
                time.sleep(self.delay)
            time.sleep(0.1)

mouse = Controller()
click_thread = ClickMouse(delay, button)
click_thread.start()

def on_press(key):
    if key == toggle_key:
        if click_thread.running:
            click_thread.stop_clicking()
            print("[STATUS] Rechtsklikken Uitgeschakeld")
        else:
            click_thread.start_clicking()
            print("[STATUS] Rechtsklikken Ingeschakeld")
    
    elif key == KeyCode(char='q'): 
        click_thread.exit()
        # listener.stop() is here not needed if you use  listener.join() in the context manager
        print("[STATUS] Programma afgesloten")
        return False # Stopt  listener

print(f"press on '{toggle_key.char}' to turn the auto clicer on/off.")
print("press on q to kill the script fully .")

with Listener(on_press=on_press) as listener:
    listener.join()

