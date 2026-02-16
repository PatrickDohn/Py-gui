import sys

from pathlib import Path

def resource_path(relative_path: str) -> str:
    """ Get absolute path to resource, works for dev and PyInstaller """
    if hasattr(sys, "_MEIPASS"):
        base_path = Path(sys._MEIPASS)
    else:
        # Go up to project root from current file
        base_path = Path(__file__).resolve().parents[2]
    return str(base_path / relative_path)

