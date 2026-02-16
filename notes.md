## Add UI files to Project
    - Design app in qt-designer app
    - save file as `.ui` file in your project directory
    - run the following command in your shell inside project
    `pyside6-uic your_ui_file.ui -o your_ui_file.py`
        - This will convert your ui file to a python QT class to import into your main.py file
    


## Access QT-Designer app
After pyside6 is installed in your project with your VM activated. Then you need to navigate to the project through the folder system. There you will find the QT-Designer app you can save that to desktop to make it easier to find.




## QuickSearch

    - QuickSearch inherits QObject to allow signals for safe thread to GUI communication
    - 'on_hotkey_pressed()' emits a QT Signal with the query instead of directly calling 'webbrowser.open()'
    which allows the main window to react safely.
    



## Building the App

    - `poetry run pyinstaller TheButtonBox.spec` run from /qt_gui
    - To test built app run `./dist/TheButtonBox/TheButtonBox`

## Creaete Icons
    - create an iconset folder. Add all png images
    - run `iconutil -c icns TheButtonBox.iconset`



## Ideas

    - Sequntial paste: Copy as many times as you want then pasting will paste everything in order.
    - 






# README 
## Back matter

### Legal disclaimer

Usage of this tool for attacking targets without prior mutual consent is illegal. It is the end user's responsibility to obey all applicable local, state, and federal laws. Developers assume no liability and are not responsible for any misuse or damage caused by this program.

### Acknowledgements

Thanks to all who helped inspire this template.

### See also

- [A simple README.md template](https://gist.github.com/DomPizzie/7a5ff55ffa9081f2de27c315f5018afc)
- [A template to make good README.md](https://gist.github.com/PurpleBooth/109311bb0361f32d87a2)
- [A sample README for all your GitHub projects](https://gist.github.com/fvcproductions/1bfc2d4aecb01a834b46)
- [A simple README.md template to kickstart projects](https://github.com/me-and-company/readme-template)