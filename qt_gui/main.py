import sys
import os

from modules.wordle_whenever import WordleGame
os.environ['SDL_AUDIODRIVER'] = 'coreaudio'

# import subprocess
from pygame import mixer
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QPushButton
from qt_gui.ui_my_window import Ui_MainWindow
# from PySide6.QtCore import QUrl
from qt_gui.modules.magic_mouse import MagicMouse
from qt_gui.modules.quack_keys import QuackKeys
from qt_gui.modules.quick_search import QuickSearch
from qt_gui.utils.get_resource_path import resource_path
# from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput

from pathlib import Path



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        # UI set up
        self.ui = Ui_MainWindow()
        self.setWindowTitle("My Cool App")
        self.ui.setupUi(self)
        self.installEventFilter(self)
        
        self.wordle_game_widget = None
        # Handle QCheckbox state changes
        # self.ui.quackKeys.setChecked(not self.ui.quackKeys.isChecked())
        self.ui.magicMouse.stateChanged.connect(self.start_mouse_event)
        self.ui.quackKeys.stateChanged.connect(self.start_quack_keys)
        self.ui.instantSearch.stateChanged.connect(self.start_instant_search)
        self.ui.WordleStartButton.clicked.connect(self.start_wordle)
        # self.ui.WordleQuitButton.clicked.connect(self.stop_wordle)

    
        

    # Handle MagicMouse activation.
    def start_mouse_event(self, state):
        print(state)
        if state == 2:
            if not hasattr(self, "magic_mouse") or self.magic_mouse is None:
                self.magic_mouse = MagicMouse()
            self.start_subprocess()
        if state == 0:
            if hasattr(self, "magic_mouse") and self.magic_mouse:
                self.stop_subprocess()

    def start_subprocess(self):   
        self.magic_mouse.start()
        QMessageBox.information(self, "Info:", "Magic Mouse started running in background.")

    def stop_subprocess(self):
        self.magic_mouse.stop()
        self.magic_mouse = None
        QMessageBox.information(self, "Info:", "Magic Mouse has stopped running.")

    # Handle QuackKeys activation:
    def start_quack_keys(self, state):
        print("QUACK", state)
        if state == 2:
            selected_items = self.ui.keySelector.selectedItems()
            selected_keys = [item.text() for item in selected_items]

            if not hasattr(self, "quack_keys") or self.quack_keys is None:
                self.quack_keys = QuackKeys(callback=self.play_sound)

            self.quack_keys.set_keys(selected_keys)
            self.start_qk_subprocess()
        if state == 0:
            if hasattr(self, "quack_keys") and self.quack_keys:
                self.stop_quack_key_subprocess()
                self.quack_keys = None

    
    def start_qk_subprocess(self): 

        try:
        # Only initialize mixer if it's not already
            if not mixer.get_init():
                mixer.init()
        
            # Load sound from PyInstaller-safe path
            sound_path = Path(resource_path("qt_gui/audio/better_quack.wav"))
            if not sound_path.exists():
                raise FileNotFoundError(f"Sound file not found: {sound_path}")
            
            self.sound = mixer.Sound(str(sound_path.resolve()))
            self.quack_keys.start()
            QMessageBox.information(self, "Info:", "Quack keys initialized.")
    
        except Exception as e:
            self.sound = None
            QMessageBox.critical(self, "Audio Error", f"Failed to initialize audio:\n{e}")

        

    def stop_quack_key_subprocess(self):
        self.quack_keys.stop()

        # Safely quit mixer if initialized
        if mixer.get_init():
            mixer.quit()
        
        self.sound = None
        QMessageBox.information(self, "Info:", "Quack Keys stopped.")
    
    def play_sound(self):
        print("Playing sound (mixer)!")
        if self.sound and mixer.get_init():
            try:
                self.sound.play()
            except Exception as e:
                print(f"Error playing sound: {e}")
        else:
            print("Sound not initialized or mixer not active.")

    # Instant Search
    def start_instant_search(self, state):
        if state == 2:
            if not hasattr(self, "instant_search") or self.instant_search is None:
                self.instant_search = QuickSearch()
            self.start_search_subprocess()
        if state == 0:
            if hasattr(self, "instant_search") and self.instant_search:
                self.stop_instant_subprocess()
                self.instant_search = None
        

            
    def start_search_subprocess(self):
        self.instant_search.start()
        QMessageBox.information(self, "Info:", "Instant search active.")

    def stop_instant_subprocess(self):
        self.instant_search.stop()
        QMessageBox.information(self, "Info:", "Instant search hotkey terminated.")



    # Wordle game
    def start_wordle(self):
        # Get the selected word length
        selected_item = self.ui.wordlSelector.selectedItems()
        if not selected_item:
            QMessageBox.warning(self, "Selection Required", "Please select a Wordle mode.")
            return

        difficulty = int(selected_item[0].text().split(":")[1].split(" ")[1])
        
        # Check if there's an existing game and clean it up
        if self.wordle_game_widget:
            self.ui.wordle_stack.removeWidget(self.wordle_game_widget)
            self.wordle_game_widget.deleteLater()
            self.wordle_game_widget = None

        # Instantiate a new WordleGameå
        self.wordle_game_widget = WordleGame()
        self.wordle_game_widget.set_difficulty(difficulty)

        # Connect the game_over signal to the handler method in this class
        self.wordle_game_widget.game_over.connect(self.handle_wordle_game_over)

        # Add the new game widget to the QStackedWidget
        self.ui.wordle_stack.addWidget(self.wordle_game_widget)
        
        # Switch to the new game board page
        self.ui.wordle_stack.setCurrentWidget(self.wordle_game_widget)

    def handle_wordle_game_over(self, result):
        if result == "win":
            QMessageBox.information(self, "Congratulations!", "You guessed the word!")
        elif result == "lose":
            QMessageBox.information(self, "Game Over", f"The correct word was {self.wordle_game_widget.target_word}")
        elif result == "quit":
            QMessageBox.information(self, "Game Quit", "You have quit the game.")
        
        # Switch back to the welcome screen
        self.ui.wordle_stack.setCurrentIndex(0)

        # Clean up the old game widget to free up memory
        self.ui.wordle_stack.removeWidget(self.wordle_game_widget)
        self.wordle_game_widget.deleteLater()
        self.wordle_game_widget = None
                
    

if __name__ == "__main__":
    import multiprocessing
    multiprocessing.set_start_method("spawn", force=True)
    multiprocessing.freeze_support()
    
    app = QApplication(sys.argv)
    app.setApplicationDisplayName("The Button Box")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())






