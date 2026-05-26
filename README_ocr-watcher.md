# OCR Watcher — Real-time Note to Text Converter

> Drop a photo of your handwritten notes into a folder, get searchable text automatically.

## Features

- **Real-time monitoring** — Watchdog detects new images instantly
- **Korean + English OCR** — Tesseract handles both languages
- **100% free** — No API keys, no internet required
- **Simple workflow** — Just drop images, get text

## Installation

### 1. Install Tesseract OCR

| OS | Command |
|---|---|
| macOS | `brew install tesseract tesseract-lang` |
| Linux | `sudo apt install tesseract-ocr tesseract-ocr-kor` |
| Windows | [Download from UB-Mannheim](https://github.com/UB-Mannheim/tesseract/wiki) |

### 2. Install Python packages

```bash
pip install watchdog pillow pytesseract
```

### 3. Run it

```bash
python ocr_watcher.py
```

## Usage

```bash
# Terminal 1 — Start the watcher
$ python ocr_watcher.py

==================================================
OCR Watcher — Real-time note to text converter
==================================================

Watching: inbox/
Output:   output/
Archive:  done/

Drop images into the inbox folder — they will be processed automatically.

# Terminal 2 — Drop a file
$ cp ~/Desktop/my_notes.jpg inbox/

# Terminal 1 shows:
Detected: my_notes.jpg
   Saved:    20260525_143022_my_notes.txt (234 chars)
   Archived: done/
```

## How it works

```
inbox/  (drop photos here)
   ↓ Watchdog detects new file
   ↓ Tesseract OCR extracts text
   ↓
output/ (text files created)
done/   (original images archived)
```

## Why I built this

I'm a Biotechnology student, and I take a lot of handwritten notes during lectures. Finding specific content later was always painful — "where did I write that?" became a regular frustration. I'd flip through notebooks for ten minutes just to find one formula.

This tool changes that. I snap a photo with my phone, drop it into the inbox folder, and within seconds I have searchable text. Ctrl+F finds anything instantly. I can also paste the text into LLMs for summarization or quiz generation.

The real-time monitoring means I never have to remember to run anything — just take a photo, drop it, done.

## FAQ

**Q: Do I need an API key?**
A: No. Completely free and offline.

**Q: Does it need internet?**
A: No. Everything runs locally on your machine.

**Q: How well does it recognize handwriting?**
A: Clean handwriting works well. Very messy scribbles or low-contrast photos can be tricky.

**Q: What image formats are supported?**
A: PNG, JPG, JPEG, BMP, TIFF.

## Requirements

- Python 3.7+
- Tesseract OCR (separate installation)
- Python packages: `watchdog`, `pillow`, `pytesseract`

## License

MIT

## Author

Geonhee Lee — Biotechnology student at CHA University
