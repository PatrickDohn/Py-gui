# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'my_window.ui'
##
## Created by: Qt User Interface Compiler version 6.8.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QMainWindow,
    QMenuBar, QCheckBox, QSizePolicy, QTabWidget, QPushButton, QStackedWidget,
    QVBoxLayout, QWidget, QComboBox, QListWidget, QAbstractItemView)

from modules.wordle_whenever import WordleGame 


all_keys = [
    # Letters
    "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z",

    # Numbers
    "0", "1", "2", "3", "4", "5", "6", "7", "8", "9",

    # Function Keys
    "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10", "F11", "F12",

    # Modifier & Control
    "Shift", "Ctrl", "Alt", "Meta", "CapsLock", "Tab", "Enter", "Esc", "Backspace", "Space",

    # Arrow & Navigation
    "Up", "Down", "Left", "Right", "Insert", "Delete", "Home", "End", "PageUp", "PageDown",

    # Symbols
    "`", "-", "=", "[", "]", "\\", ";", "'", ",", ".", "/", "~",
    "!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "_", "+"
]



class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"Terrible App")
        MainWindow.resize(700, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(40, 70, 171, 371))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")

        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.quackKeys = QCheckBox(self.verticalLayoutWidget)
        self.quackKeys.setObjectName(u"Quack Keys")

        self.verticalLayout.addWidget(self.quackKeys)

        self.magicMouse = QCheckBox(self.verticalLayoutWidget)
        self.magicMouse.setObjectName(u"Magic Mouse")

        self.verticalLayout.addWidget(self.magicMouse)

        self.instantSearch = QCheckBox(self.verticalLayoutWidget)
        self.instantSearch.setObjectName(u"Instant Search")

        self.verticalLayout.addWidget(self.instantSearch)

        # self.browserTabCloserCheckBox = QCheckBox(self.verticalLayoutWidget)
        # self.browserTabCloserCheckBox.setObjectName(u"Maybe Not")
        # self.verticalLayout.addWidget(self.browserTabCloserCheckBox)

        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(200, 0, 161, 71))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.horizontalLayoutWidget)
        self.label.setObjectName(u"label")

        self.horizontalLayout.addWidget(self.label)

        self.verticalLayoutWidget_2 = QWidget(self.centralwidget)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(215, 70, 400, 371))
        self.verticalLayout_2 = QVBoxLayout(self.verticalLayoutWidget_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.tabWidget = QTabWidget(self.verticalLayoutWidget_2)
        self.tabWidget.setObjectName(u"tabWidget")

        self.QuackKeyTab = QWidget()
        self.QuackKeyTab.setObjectName(u"tab_1")
        self.Qk_label = QLabel(self.QuackKeyTab)
        self.Qk_label.setObjectName(u"label_1")
        self.Qk_label.setGeometry(QRect(10, 30, 380, 150))  # Make it wider/taller
        self.Qk_label.setWordWrap(True)

        self.keySelectorLabel = QLabel(self.QuackKeyTab)
        self.keySelectorLabel.setObjectName(u"keySelectorLabel")
        self.keySelectorLabel.setGeometry(QRect(10, 150, 200, 16))
        self.keySelectorLabel.setText("Select Key(s) (optional):")

        self.keySelector = QListWidget(self.QuackKeyTab)  # Add to your desired tab
        self.keySelector.setObjectName("keySelector")
        self.keySelector.setGeometry(10, 170, 200, 150)  # Adjust as needed
        self.keySelector.setSelectionMode(QAbstractItemView.MultiSelection)

        for key in all_keys:
            self.keySelector.addItem(key)

        self.tabWidget.addTab(self.QuackKeyTab, "")

        self.MagicMouseTab = QWidget()
        self.MagicMouseTab.setObjectName(u"MagicMouseTab")
        self.MagicMouseLabel = QLabel(self.MagicMouseTab)
        self.MagicMouseLabel.setObjectName(u"MagicMouseLabel")
        self.MagicMouseLabel.setGeometry(QRect(10, 30, 380, 150))
        self.MagicMouseLabel.setWordWrap(True)
        self.tabWidget.addTab(self.MagicMouseTab, "")

        self.SearchTab = QWidget()
        self.SearchTab.setObjectName(u"SearchTab")
        self.InstantSearchLabel = QLabel(self.SearchTab)
        self.InstantSearchLabel.setGeometry(QRect(10, 30, 380, 170))
        self.InstantSearchLabel.setWordWrap(True)
        self.tabWidget.addTab(self.SearchTab, "")

# Wordle...
        self.WordleWheneverTab = QWidget()
        self.WordleWheneverTab.setObjectName("WordleWheneverTab")
        
        # Create a layout for the tab itself
        wordle_tab_layout = QVBoxLayout(self.WordleWheneverTab)

        # Create the QStackedWidget
        self.wordle_stack = QStackedWidget()
        wordle_tab_layout.addWidget(self.wordle_stack)

     # --- Create the "Welcome" page (Index 0) ---
        # Create a dedicated QWidget for the welcome screen
        self.wordle_welcome_page = QWidget()
        welcome_layout = QVBoxLayout(self.wordle_welcome_page)

        # Create and add the label
        self.WordleLabel = QLabel(self.WordleWheneverTab)
        self.WordleLabel.setObjectName("WordleLabel")
        self.WordleLabel.setWordWrap(True)
        self.WordleLabel.setText("When you want to play Wordle!")
        welcome_layout.addWidget(self.WordleLabel)

        # Create and add the mode selection label
        self.wordlSelectorLabel = QLabel(self.WordleWheneverTab)
        self.wordlSelectorLabel.setObjectName("wordleSelctorLabel")
        self.wordlSelectorLabel.setText("Select wordle mode:")
        welcome_layout.addWidget(self.wordlSelectorLabel)

        # Create and add the list widget
        self.wordlSelector = QListWidget(self.WordleWheneverTab)
        self.wordlSelector.setObjectName("wordleSelector")
        self.wordlSelector.addItems([
            "Normal: 5 letters",
            "Difficult: 7 letters",
            "Insanity: 9 letters"
        ])
        welcome_layout.addWidget(self.wordlSelector)
        
        # Create and add the start button
        self.WordleStartButton = QPushButton("Click me")
        welcome_layout.addWidget(self.WordleStartButton)
        welcome_layout.addStretch() # Add a stretch to make widgets expand

    # --- Create the "Game" page (Index 1) ---
        self.wordle_game_page = QWidget()
        game = WordleGame()
        game_layout = QVBoxLayout(self.wordle_game_page)
        game_layout.addWidget(game)
        game_layout.addStretch() # This is also crucial for the Game page

        # Add the pages to the QStackedWidget
        self.wordle_stack.addWidget(self.wordle_welcome_page) # Index 0
        self.wordle_stack.addWidget(self.wordle_game_page)   # Index 1

        # Finally, add the tab to your tab widget
        self.tabWidget.addTab(self.WordleWheneverTab, "")

     
     
        # self.wordle_board = WordleTab()
        # wordle_layout = QVBoxLayout(self.WordleWhenever)
        # wordle_layout.addWidget(self.wordle_board)

        self.verticalLayout_2.addWidget(self.tabWidget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 500, 37))
        MainWindow.setMenuBar(self.menubar)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Scripty", None))
        self.quackKeys.setText(QCoreApplication.translate("MainWindow", u"Quack Keys", None))
        self.magicMouse.setText(QCoreApplication.translate("MainWindow", u"Magic Mouse", None))
        self.instantSearch.setText(QCoreApplication.translate("MainWindow", u"Instant Search", None))
        # self.browserTabCloserCheckBox.setText(QCoreApplication.translate("MainWindow", u"Maybe Not...", None))
        # self.label.setText(QCoreApplication.translate("MainWindow", u"My Cool App", None))
        # instant_search_desc = u"When Instant Search is active, it allows you to quickly search highlighted text with a simple keyboard shortcut. Just highlight any text on your screen, then press Cmd + Ctrl + A. The script will automatically copy the selected text, open your default web browser, and perform a Google search for it—instantly, with no extra steps."
        instant_search_sarcastic = u"You mean to tell me that with Instant Search active, I can simply highlight text and press Cmd + Ctrl + A to magically copy it, open my browser (because who really wants to do that themselves?), and then have Google spoon-feed me the results? It's almost as if someone thought, 'Hmm, how can we make searching... even easier?' Truly revolutionary; I was getting so tired of those two whole extra steps. My fingers are simply exhausted from all that clicking and typing. Thank goodness for this groundbreaking innovation that saves us from such arduous labor."
        # str = u"Quack Keys is a playful automation tool that adds fun to your typing. When active, it plays a quacking sound every time a key is pressed. Users can choose specific keys that trigger the sound, or leave the selection empty to make every keypress quack. It’s a lighthearted way to bring some humor—or chaos—to your keyboard activity."
        quack_keys_sarcastic = u"Quack Keys: Because what’s better than productivity? Chaos. With every keystroke, enjoy the majestic sound of a duck quacking. Want it on every key? Go for it. Just a few? Sure. It’s the auditory nightmare you never knew you needed."

        magic_mouse_sarcastic = u"Magic Mouse: Because who *doesn't* want their mouse to randomly teleport across the screen every time they click? Tired of precision and productivity? Activate Magic Mouse and enjoy a delightful game of 'where did my cursor go?' with every click. Pure chaos, zero utility — just the way we like it."

        self.Qk_label.setText(QCoreApplication.translate("MainWindow", quack_keys_sarcastic, None))
        self.InstantSearchLabel.setText(QCoreApplication.translate("MainWindow", instant_search_sarcastic, None))
        self.MagicMouseLabel.setText(QCoreApplication.translate("MainWindow", magic_mouse_sarcastic, None))
        self.WordleLabel.setText(QCoreApplication.translate("MainWindow", "Who wants to wait a whole 24 hours to play a word guessing game? No one. Now play wordle whenever you! With some fun new twists.", None))

        self.tabWidget.setTabText(self.tabWidget.indexOf(self.QuackKeyTab), QCoreApplication.translate("MainWindow", u"Quack Keys", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.MagicMouseTab), QCoreApplication.translate("MainWindow", u"Magic Mouse", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.SearchTab), QCoreApplication.translate("MainWindow", u"Instant Search", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.WordleWheneverTab), QCoreApplication.translate("MainWindow", u"Wordle Whenever", None))
    # retranslateUi
    


