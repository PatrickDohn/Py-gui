import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QGridLayout, QVBoxLayout, QPushButton, 
    QLabel, QSizePolicy, QLineEdit, QMessageBox
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont
import string
import random

from utils.get_random_word import get_word

# Separate word lists for different difficulty modes
WORD_LIST_5 = ["APPLE", "ABODE", "BRING", "COLOR", "CROWN", "DREAM", "EAGLE", "FIGHT", "GLOWS", "HORSE"]
WORD_LIST_7 = ["PROGRAM", "PROJECT", "SECTION", "DEVELOPER", "PYTHON", "CODEING", "COMPILE", "DISPLAY"]
WORD_LIST_9 = ["PYTHONICS", "MULTITASK", "PYINSTALL", "PYGAME", "STYLESHEET", "FRAMEWORK"]

class WordleGame(QWidget):
    """
    A self-contained Wordle game widget.

    This widget includes the game grid, a virtual keyboard, and all the logic
    required to play the game.
    """
    # Signal to notify parent when the game is over
    game_over = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(self._get_stylesheet())

        self.word_lists = {
            5: WORD_LIST_5,
            7: WORD_LIST_7,
            9: WORD_LIST_9
        }

        self.target_word = ""
        self.current_guess = ""
        self.current_row = 0
        self.word_length = 5
        self.max_guesses = 6

        self._init_ui()

    def set_difficulty(self, word_length):
        """Sets the difficulty and resets the game board."""
        if word_length in self.word_lists:
            self.word_length = word_length
            self.max_guesses = 7 if word_length > 5 else 6
            self.target_word = get_word()
            self.reset_game()
        else:
            QMessageBox.critical(self, "Error", f"Invalid word length: {word_length}")

    def reset_game(self):
        """Resets the game state and UI for a new round."""
        self.current_guess = ""
        self.current_row = 0
        # Clear the current grid
        for i in reversed(range(self.guess_grid.count())):
            self.guess_grid.itemAt(i).widget().setParent(None)
        self._create_guess_grid()
        
    def _init_ui(self):
        """Initializes the game board and keyboard UI."""
        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Game Board
        self.guess_grid = QGridLayout()
        self.guess_grid.setSpacing(5)
        self._create_guess_grid()
        main_layout.addLayout(self.guess_grid)


        # Spacer to separate the grid and keyboard
        main_layout.addStretch()

        # Virtual Keyboard
        self.keyboard_layout = QGridLayout()
        self.keyboard_layout.setSpacing(5)
        self._create_virtual_keyboard()
        main_layout.addLayout(self.keyboard_layout)


        self.quit_button = QPushButton("Quit")
        self.quit_button.clicked.connect(lambda: self.game_over.emit("quit"))
        main_layout.addWidget(self.quit_button)

        
    def _create_guess_grid(self):
        """Creates a grid of QLabel widgets to represent the game board."""
        self.tiles = []
        for row in range(self.max_guesses):
            row_tiles = []
            for col in range(self.word_length):
                tile = QLabel("")
                tile.setAlignment(Qt.AlignmentFlag.AlignCenter)
                # Set a flexible size policy for the tiles
                tile.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
                tile.setFixedSize(20, 20) # Set a fixed size
                tile.setProperty("status", "empty")
                tile.setWordWrap(True)
                self.guess_grid.addWidget(tile, row, col)
                row_tiles.append(tile)
            self.tiles.append(row_tiles)

    def _create_virtual_keyboard(self):
        """Creates the on-screen keyboard."""
        keyboard_rows = [
            "QWERTYUIOP",
            "ASDFGHJKL",
            "ZXCVBNM"
        ]
        
        # First row of keys
        for i, key in enumerate(keyboard_rows[0]):
            self._add_key_button(key, 0, i)
        
        # Second row of keys
        for i, key in enumerate(keyboard_rows[1]):
            self._add_key_button(key, 1, i + 0.5) # Shift keys slightly for alignment
            
        # Third row of keys
        self._add_key_button("ENTER", 2, 0, colspan=2)
        for i, key in enumerate(keyboard_rows[2]):
            self._add_key_button(key, 2, i + 2.5)
        self._add_key_button("DELETE", 2, 9, colspan=2)

    def _add_key_button(self, text, row, col, colspan=1):
        """Helper function to create and add a key button."""
        button = QPushButton(text)
        button.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        button.setMinimumSize(20, 30)
        button.clicked.connect(lambda: self._handle_key_press(text))
        self.keyboard_layout.addWidget(button, row, col, 1, colspan)

    def _handle_key_press(self, key):
        """Handles input from the virtual keyboard."""
        if key == "ENTER":
            if len(self.current_guess) == self.word_length:
                self._check_guess()
        elif key == "DELETE":
            if self.current_guess:
                self.current_guess = self.current_guess[:-1]
                self._update_display()
        else:
            if len(self.current_guess) < self.word_length:
                self.current_guess += key
                self._update_display()

    def _update_display(self):
        """Updates the tiles on the board with the current guess."""
        for i, char in enumerate(self.current_guess):
            self.tiles[self.current_row][i].setText(char)
            self.tiles[self.current_row][i].setProperty("status", "filled")
            self.tiles[self.current_row][i].style().polish(self.tiles[self.current_row][i])
            
        # Clear remaining tiles in the current row
        for i in range(len(self.current_guess), self.word_length):
            self.tiles[self.current_row][i].setText("")
            self.tiles[self.current_row][i].setProperty("status", "empty")
            self.tiles[self.current_row][i].style().polish(self.tiles[self.current_row][i])

    def _check_guess(self):
        """Checks the current guess and updates the tiles' colors."""
        guess = self.current_guess
        temp_target = list(self.target_word)
        
        # First pass for correct letters in the correct position
        for i in range(self.word_length):
            if guess[i] == self.target_word[i]:
                self.tiles[self.current_row][i].setProperty("status", "correct")
                temp_target[i] = None
        
        # Second pass for correct letters in the wrong position or absent
        for i in range(self.word_length):
            if self.tiles[self.current_row][i].property("status") != "correct":
                if guess[i] in temp_target:
                    self.tiles[self.current_row][i].setProperty("status", "present")
                    temp_target[temp_target.index(guess[i])] = None
                else:
                    self.tiles[self.current_row][i].setProperty("status", "absent")
            
            # Repolish the tile to apply the new stylesheet property
            self.tiles[self.current_row][i].style().polish(self.tiles[self.current_row][i])

        # Check for win/lose conditions
        if self.current_guess == self.target_word:
            self.game_over.emit("win")
        elif self.current_row + 1 == self.max_guesses:
            self.game_over.emit("lose")
        else:
            self.current_row += 1
            self.current_guess = ""
    
    def _game_over(self, result):
        """Handles the end of the game (win or lose)."""
        # This will be handled by the parent QStackedWidget or main window
        pass

    def _get_stylesheet(self):
        """
        Defines the Qt Style Sheet (QSS) for the game board and keyboard.
        """
        return """
            QWidget {
                background-color: #121213;
                color: #FFFFFF;
                font-family: Arial, sans-serif;
            }

            QLabel {
                font-size: 12px;
                font-weight: bold;
                border: 2px solid #8F8C8C;
                border-radius: 5px;
                background-color: transparent;
            }
            
            QLabel[status="filled"] {
                border: 2px solid #565758;
                background-color: transparent;
            }

            QLabel[status="correct"] {
                border: none;
                background-color: #538D4E; /* Green */
            }

            QLabel[status="present"] {
                border: none;
                background-color: #B59F3B; /* Yellow */
            }

            QLabel[status="absent"] {
                border: none;
                background-color: #3A3A3C; /* Dark Gray */
            }

            QPushButton {
                background-color: #818384;
                color: #FFFFFF;
                font-size: 6px;
                font-weight: bold;
                border: none;
                padding: 10px;
                border-radius: 4px;
            }
            
            QPushButton:hover {
                background-color: #929495;
            }
        """