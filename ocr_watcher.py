#!/usr/bin/env python3
"""
ocr_watcher.py - Real-time OCR note converter

Drop an image into the inbox folder, get extracted text automatically.
No API keys required. Uses Tesseract OCR locally.
"""

import os
import time
import shutil
from pathlib import Path
from datetime import datetime

# Configuration
WATCH_FOLDER = "inbox"          # Drop images here
OUTPUT_FOLDER = "output"        # Extracted text appears here
PROCESSED_FOLDER = "done"       # Originals archived here
OCR_LANG = "kor+eng"            # Korean + English
SUPPORTED_FORMATS = (".png", ".jpg", ".jpeg", ".bmp", ".tiff")

# Dependency check
try:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler
    from PIL import Image
    import pytesseract
except ImportError as e:
    print(f"Missing package: {e}")
    print("\nInstall command:")
    print("  pip install watchdog pillow pytesseract")
    print("\nYou also need Tesseract OCR:")
    print("  macOS:   brew install tesseract tesseract-lang")
    print("  Linux:   sudo apt install tesseract-ocr tesseract-ocr-kor")
    print("  Windows: https://github.com/UB-Mannheim/tesseract/wiki")
    exit(1)


def find_tesseract():
    """Locate the Tesseract executable across common install paths."""
    paths = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
        "/usr/bin/tesseract",
        "/usr/local/bin/tesseract",
        "/opt/homebrew/bin/tesseract",
    ]
    for path in paths:
        if os.path.exists(path):
            pytesseract.pytesseract.tesseract_cmd = path
            return True
    return False


class NoteHandler(FileSystemEventHandler):
    """Handles new image files dropped into the watch folder."""

    def on_created(self, event):
        if event.is_directory:
            return

        file_path = Path(event.src_path)
        if file_path.suffix.lower() not in SUPPORTED_FORMATS:
            return

        # Wait for file write to complete
        time.sleep(0.5)
        self.process(file_path)

    def process(self, image_path: Path):
        """Run OCR on an image and save the extracted text."""
        print(f"\nDetected: {image_path.name}")

        try:
            # Run OCR
            img = Image.open(image_path)
            text = pytesseract.image_to_string(img, lang=OCR_LANG)

            if not text.strip():
                print("   No text found (image may be blank or too low quality)")
                return

            # Save text output
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = Path(OUTPUT_FOLDER) / f"{timestamp}_{image_path.stem}.txt"
            output_file.write_text(text.strip(), encoding="utf-8")

            print(f"   Saved:    {output_file.name} ({len(text)} chars)")

            # Archive original
            shutil.move(str(image_path), str(Path(PROCESSED_FOLDER) / image_path.name))
            print(f"   Archived: {PROCESSED_FOLDER}/")

        except Exception as e:
            print(f"   Error: {e}")


def main():
    print("=" * 50)
    print("OCR Watcher — Real-time note to text converter")
    print("=" * 50)

    # Verify Tesseract is available
    if not find_tesseract():
        print("\nTesseract OCR not found.")
        print("\nInstall:")
        print("  macOS:   brew install tesseract tesseract-lang")
        print("  Linux:   sudo apt install tesseract-ocr tesseract-ocr-kor")
        print("  Windows: https://github.com/UB-Mannheim/tesseract/wiki")
        return

    # Create required folders
    for folder in [WATCH_FOLDER, OUTPUT_FOLDER, PROCESSED_FOLDER]:
        Path(folder).mkdir(exist_ok=True)

    print(f"\nWatching: {WATCH_FOLDER}/")
    print(f"Output:   {OUTPUT_FOLDER}/")
    print(f"Archive:  {PROCESSED_FOLDER}/")
    print("\nDrop images into the inbox folder — they will be processed automatically.")
    print("Stop with Ctrl+C\n")

    # Start watcher
    observer = Observer()
    observer.schedule(NoteHandler(), WATCH_FOLDER, recursive=False)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\n\nStopping...")
    observer.join()


if __name__ == "__main__":
    main()
