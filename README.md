# PDF to Word Converter

A simple desktop app that converts PDF files to Word (.docx) format with a clean graphical interface. No installation or setup required — just download and run.

---

## How to Use

### Option 1: Using the executable (easiest — recommended)

1. Open the folder where you downloaded the files
2. Go into the `dist` folder
3. **Double-click** `ConversorPDFaWord.exe`
4. A window will open that looks like this:

```
┌─────────────────────────────────────┐
│  Conversor PDF a Word               │
│                                     │
│  ┌─ PDF File ─────────────────────┐ │
│  │ [                 ] [Select PDF│ │
│  │                     ]           │ │
│  └────────────────────────────────┘ │
│  ┌─ Save as Word ─────────────────┐ │
│  │ [                 ] [Save As...│ │
│  │                     ]           │ │
│  └────────────────────────────────┘ │
│                                     │
│  [███████████████████████████]      │
│                                     │
│         [  Convert  ]               │
└─────────────────────────────────────┘
```

5. **Step by step:**
   - Click the **"Select PDF"** button
   - Choose your PDF file and click **"Open"**
   - (Optional) Click **"Save As..."** to choose where to save the Word file
   - Click the **"Convert"** button
   - Wait a few seconds for the conversion to finish
   - A message will appear saying **"Conversion completed successfully"**
   - Your Word file is ready in the same folder as the PDF (or wherever you chose to save it)

### ⚠️ Important — First Time Running

The first time you open the program, **Windows might show a warning** that says:
- *"Windows protected your PC"*
- *"Windows Defender SmartScreen prevented an unrecognized app from starting"*

This is normal. The program is new and doesn't have a digital signature yet. To run it:

1. Click the **"More info"** text
2. Then click **"Run anyway"**
3. The program will open normally

### Option 2: Using the command line (advanced users)

```
ConversorPDFaWord.exe document.pdf
```

Or with a custom output name:

```
ConversorPDFaWord.exe document.pdf -o output.docx
```

### Option 3: Running the Python scripts directly

If you have Python installed, you can also run the source code:

```
pip install pdf2docx
python conversor_pdf_word_gui.py
```

Or for the command-line version:

```
python conversor_pdf_word.py document.pdf
```

---

## Requirements

### If using the executable (.exe):
- **None**. The executable includes Python, all libraries, and everything needed
- Works on **Windows 10 or Windows 11** (64-bit)
- No internet connection required
- No installation needed

### If using the Python scripts (.py):
- Python 3.8 or higher
- Install required libraries:
  ```
  pip install pdf2docx
  ```
  (Alternative: `pip install PyMuPDF python-docx`)

---

## Project Structure

```
pdf-to-word-converter/
├── model.py                       # Core conversion logic
├── view.py                        # User interface (CLI + GUI)
├── controller.py                  # Orchestrator between view and model
├── conversor_pdf_word.py          # Command-line entry point
├── conversor_pdf_word_gui.py      # GUI entry point
├── build.bat                      # Script to rebuild the .exe on Windows
├── README.md                      # This file
└── dist/
    └── ConversorPDFaWord.exe      # Standalone executable (89 MB)
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "File not found" error | Make sure the PDF exists and isn't corrupted |
| Program won't open | Make sure you're on Windows 10 or 11 (64-bit) |
| Conversion fails | The PDF might be password-protected or have very complex images |
| Antivirus blocks the .exe | Add the program to your antivirus exclusions list |
| SmartScreen warning | Click "More info" → "Run anyway" (see instructions above) |
| "DLL not found" error | Make sure you're using the .exe from the `dist` folder, not the .py files |

---

## Notes

- The program **does not need internet** to work
- The program **does not collect any data**
- The original PDF file is **never modified** — a new Word file is created
- If the PDF has many images, the conversion may take a few extra seconds
- The .exe was built with Python 3.14.6 using PyInstaller

---

## Building from Source (for developers)

If you want to rebuild the .exe yourself:

1. Install Python on Windows
2. Run `pip install pyinstaller pdf2docx`
3. Double-click `build.bat` or run:
   ```
   pyinstaller --onefile --windowed --name "ConversorPDFaWord" --add-data "model.py;." --add-data "view.py;." --add-data "controller.py;." conversor_pdf_word_gui.py
   ```
4. The new .exe will be in the `dist` folder

---

## License

This project is free to use.
