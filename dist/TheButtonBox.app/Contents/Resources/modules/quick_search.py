from multiprocessing import Process, Pipe
from qt_gui.utils.hotkey_process import start_hotkey_listener
from pynput.keyboard import Key, Controller
from threading import Thread
from PySide6.QtCore import QObject, Signal
import pyperclip
import time
import webbrowser



class QuickSearch(QObject):
    hotkey_triggered = Signal(str)

    def __init__(self):
        super().__init__()
        self.process = None
        self.parent_conn, self.child_conn = Pipe()
        self.listener_thread = None
        self._running = False
        self.keyboard = Controller()
        self.hotkey_triggered.connect(self.open_search_url)

    def on_hotkey_pressed(self):
        query_term = self.get_highlighted_text()
        self.hotkey_triggered.emit(query_term)
        

    def open_search_url(self, query_term):
        base_url = "https://www.google.com/search?"
        full_url = f"{base_url}q={query_term}"
        webbrowser.open(full_url)
        

    def _listen_to_pipe(self):
        while self._running:
            if self.parent_conn.poll():
                msg = self.parent_conn.recv()
                if msg == "hotkey_pressed":
                    self.on_hotkey_pressed()
                elif msg.startswith("error:"):
                    print(f"[Error in hotkey process] {msg}")
    
    def get_highlighted_text(self):
        # Clear clipboard first to avoid stale data
        pyperclip.copy("")
        
        # Simulate Cmd+C (or Ctrl+C)
        with self.keyboard.pressed(Key.cmd):
            self.keyboard.press('c')
            self.keyboard.release('c')

        time.sleep(0.3)  # Small delay to let clipboard update
        return pyperclip.paste()


    def start(self):
        if self.process is None or not self.process.is_alive():
            self._running = True
            self.process = Process(target=start_hotkey_listener, args=(self.child_conn,))
            self.process.start()

            self.listener_thread = Thread(target=self._listen_to_pipe, daemon=True)
            self.listener_thread.start()

    def stop(self):
        self._running = False
        if self.process and self.process.is_alive():
            self.parent_conn.send("stop")
            self.process.join()
        
