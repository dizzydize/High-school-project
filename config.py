# config.py
# Basic settings for the roulette tracker, all in one place.

import platform
import shutil

# Name of the Google Sheet (must be shared with the service account email)
SHEET_NAME = "Roulette Tracker"

# Service account key file downloaded from Google Cloud (never commit this!)
CREDENTIALS_FILE = "credentials.json"


def find_tesseract():
    """Return the path to tesseract.exe (Windows) or just 'tesseract' (Mac/Linux)."""
    # If tesseract is on the PATH, use that
    on_path = shutil.which("tesseract")
    if on_path:
        return on_path

    # Default install location of the Windows installer
    if platform.system() == "Windows":
        return r"C:\Program Files\Tesseract-OCR\tesseract.exe"

    return "tesseract"


TESSERACT_PATH = find_tesseract()
