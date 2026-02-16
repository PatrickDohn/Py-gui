from pynput.keyboard import Key, Listener
import time

# Map readable strings to special Key constants
SPECIAL_KEY_MAP = {
    "space": Key.space,
    "enter": Key.enter,
    "tab": Key.tab,
    "backspace": Key.backspace,
    "esc": Key.esc,
    "delete": Key.delete,
    "shift": Key.shift,
    "ctrl": Key.ctrl,
    "alt": Key.alt,
    "capslock": Key.caps_lock,
    "home": Key.home,
    "end": Key.end,
    "pageup": Key.page_up,
    "pagedown": Key.page_down,
    "left": Key.left,
    "right": Key.right,
    "up": Key.up,
    "down": Key.down,
    "f12": Key.media_volume_up,
    "f11": Key.media_volume_down,
    "f10": Key.media_volume_mute,
    "f9": Key.media_next,
    "f8": Key.media_play_pause,
    "f7": Key.media_previous,
    "f3": Key.f3,
    "f1": Key.f1,
    "f2": Key.f2,
    "f5": Key.f5,
    "f6": Key.f6,
    "f4": Key.f4,
    "f13": Key.f13,
    "f14": Key.f14,
    "f15": Key.f15,
    "f16": Key.f16,
    "f17": Key.f17,
    "f18": Key.f18,
    "f19": Key.f19
}

VK_TO_KEY = {
    145: Key.f1,
    144: Key.f2,
    160: Key.f3,
    131: Key.f4,
    177: Key.f4,
    176: Key.f5,
    178: Key.f6
}

def resolve_key(key):
    if hasattr(key, "vk") and key.vk in VK_TO_KEY:
            return VK_TO_KEY[key.vk] 
    return key

# Background Process
# Sets up pyinput listener and on each key press sends the message "pressed"
# through the connection (child end of the pipe) in the Quack keys class initializer
def keyboard_process(conn, keys_to_listen=None) -> None:
    def on_press(key) -> None:
        actual_key = resolve_key(key)
        if len(keys_to_listen) == 0:
            conn.send("pressed")
        

        try:
            key_char = actual_key.char.lower()
            if key_char in keys_to_listen or key_char.capitalize() in keys_to_listen:
                # print(key_char, "in listen")
                conn.send("pressed")
        except AttributeError:
                for label, special in SPECIAL_KEY_MAP.items():
                    if actual_key == special and label.capitalize() in keys_to_listen:

                        conn.send("pressed")
  

    try:
        with Listener(on_press=on_press) as listener:
            while True:
                if conn.poll():
                    try:
                        if conn.recv() == "stop":
                            break
                    except EOFError:
                        print("EOFError: Parent connection closed")
                        break
                time.sleep(0.01)
            listener.stop()
    except Exception as e:
        print("Listener crashed:", e)