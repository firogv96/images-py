import os
import sys
import eel


def get_base_path():
    """Get absolute path to resource, works for dev and for PyInstaller"""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return base_path


def main():
    # Path to ui
    base_dir = get_base_path()
    ui_path = os.path.join(base_dir, "ui")

    if not os.path.exists(ui_path):
        print(f"Error: Could not find UI at {ui_path}")
        sys.exit(1)

    # Initialize eel with the ui folder
    eel.init(ui_path)

    # Import the backend module so functions marked with @eel.expose are registered
    import backend.api

    # Start the app
    try:
        eel.start("index.html", size=(840, 615), port=0)
    except (SystemExit, MemoryError, KeyboardInterrupt):
        pass


if __name__ == "__main__":
    main()
