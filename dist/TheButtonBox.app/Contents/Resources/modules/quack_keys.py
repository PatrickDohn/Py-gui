from multiprocessing import Process, Pipe
from multiprocessing.connection import Connection
from qt_gui.utils.keyboard_process import keyboard_process



class QuackKeys:
    def __init__(self, callback, keys=None):
        self.process = None
        self.callback = callback
        self.keys = keys or []
        self.parent_conn = None
        self.child_conn = None

    def set_keys(self, keys):
        self.keys = keys

    def start(self):
        self.stop()  # ensure no lingering processes or pipes
        self.parent_conn, self.child_conn = Pipe()
        self.process = Process(target=keyboard_process, args=(self.child_conn, self.keys))
        self.process.start()
        self.listen_loop()


    def listen_loop(self):
        from PySide6.QtCore import QTimer
        self.timer = QTimer()
        self.timer.timeout.connect(self.check_signal)
        self.timer.start(10)

    def check_signal(self):
        while self.parent_conn.poll():
            msg = self.parent_conn.recv()
            if msg == "pressed":
                self.callback()

    def stop(self):
        if self.process and self.process.is_alive():
            self.parent_conn.send("stop")
            self.process.join()
        if hasattr(self, "timer"):
            self.timer.stop()
        self.process = None
        self.parent_conn = None
        self.child_conn = None
    
# This version of QuackKeys creates a separate process to listen for global keypresses using pynput, 
# then sends messages back to the main Qt application using a Pipe. 
# It's a safer way to isolate the keyboard listener to avoid crashing or freezing the main GUI thread.
