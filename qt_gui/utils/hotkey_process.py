# utils/hotkey_process.py
from pynput import keyboard
from pynput.keyboard import HotKey
import time

def start_hotkey_listener(conn):
    hotkey_combo = HotKey.parse('<cmd>+<ctrl>+a')
    hotkey = HotKey(hotkey_combo, lambda: conn.send("hotkey_pressed"))

    def on_press(key):
        hotkey.press(listener.canonical(key))

    def on_release(key):
        hotkey.release(listener.canonical(key))

    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        while True:
            if conn.poll():
                msg = conn.recv()
                if msg == "stop":
                    break
            time.sleep(0.01)  # prevent busy looping

        listener.stop()





