# Developer Documentation (DEV.md)

Welcome to the internal developer knowledge base for the **Floral Local Spell Checker**. This document explains the architecture and key components of the application.

## 🏗️ Architecture
The project follows a standard Object-Oriented paradigm using a single main class (`SpellCheckerApp`) that encapsulates both the Application State and User Interface. 
- **Frontend**: GUI developed using Python's built-in `tkinter` library.
- **Backend/Logic**: Word tokenization and spell correction powered by `TextBlob`.

## 📂 File Structure
- `spell_checker.py`: The entry point and core application logic.
- `floral_bg.png`: The background graphic for the UI.
- `requirements.txt`: Python package dependencies.
- `README.md`: End-user guide.
- `DEV.md`: Developer guide (this file).

## 🧩 Key Methods & Functions

### `__init__(self, root)`
Initializes the main window `root`, configures default dimensions, and defines the global color palette (`pastel_green`, `cream`, `dark_green`, etc.).

### `setup_background(self)`
Handles mapping the background image to a `tk.Label` that fills the window dynamically using `.place(relwidth=1, relheight=1)`.
- **Fault Tolerance**: If `floral_bg.png` is deleted or inaccessible, this safely catches the exception and transitions to the fallback `_apply_fallback_background()` function.

### `setup_ui(self)`
Organizes and places the frames, labels, scrollable text areas (`ScrolledText`), and the primary action button. 

### `json_parsing_engine(self, original_text, corrected_text)`
*Simulates* a data-parsing engine. Although there is no external API communicating JSON responses, this internal engine:
1. Splits raw and corrected Strings into individual words.
2. Compares token lengths and evaluates changes word-by-word.
3. Packages the results into a Python Dictionary.
4. Uses `json.dumps()` to print the highly structured data payload to standard output (`sys.stdout`) for developer logging and debugging.

### `process_text(self)`
The central event handler mapped to the **"Correct Text"** button. This function acts as the controller:
1. Grabs `raw_text` from the user input.
2. Passes it to `TextBlob.correct()`.
3. Calls the `json_parsing_engine()` for background data parsing.
4. Temporarily enables the read-only output widget to inject the `corrected_text`, and disables it immediately afterward.

---
## 🎨 Theming Modifications
To adjust the app's aesthetic globally, simply modify the hex color properties located in the `__init__` constructor.
```python
self.pastel_green = "#e2f0cb"
self.cream = "#fffdd0"
self.dark_green = "#4F7942"
```

## 🚀 Expanding Features
If you plan to add grammar rules (as TextBlob primarily handles standard spelling), consider integrating the `language_tool_python` library for deeper contextual linguistic checks locally.
