# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['qt_gui/main.py'],
    pathex=['qt_gui/qt_gui'],
    binaries=[],
    datas=[
        ('qt_gui/audio/better_quack.wav', 'qt_gui/audio'),
        ('qt_gui/ui_my_window.py', 'qt_gui'),
        ('qt_gui/modules/*', 'modules'), 
    ],
    hiddenimports=['pygame.mixer', 'pyautogui', 'pynput', 'pyperclip'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['lzma'],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='TheButtonBox',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='qt_gui/TheButtonBox.icns'
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='TheButtonBox'
)

app = BUNDLE(
    coll,
    name='TheButtonBox.app',
    icon='qt_gui/TheButtonBox.icns',
    bundle_identifier='com.yourname.thebuttonbox'
)
