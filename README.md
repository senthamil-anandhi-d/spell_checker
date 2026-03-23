---
title: Floral Spell Checker
emoji: 🍀
colorFrom: green
colorTo: lime
sdk: streamlit
app_file: app.py
pinned: false
---

# Floral Local Spell Checker

A beautiful desktop application built with Python and Tkinter that locally corrects spelling and grammar for technical content. 

This app functions entirely offline without the need for external APIs, utilizing `TextBlob` for robust natural language processing. It features a soothing floral visual design based on pastel green and cream.

## Features
- **Local Grammar & Spell Checking**: Powered by TextBlob, ensuring privacy and speed.
- **Floral Theme**: Soft, pastel aesthetics with a built-in image fallback handling mechanism.
- **Simulated JSON Mapping**: A built-in engine that visually maps original input words to their corrected states, simulating a JSON API response in your developer console.
- **Responsive Tkinter UI**: User-friendly desktop application layout with scrollable text areas.

## Prerequisites
- Python 3.7 or higher installed on your system.
- `pip` (Python package installer).

## Installation

1. Clone or download this project to your local machine.
2. Open your terminal or command prompt in the project's root folder.
3. Install the required dependency (`textblob`):
   ```bash
   pip install -r requirements.txt
   ```
*(Note: If TextBlob requires additional corpora for your operating system, simply run `python -m textblob.download_corpora`.)*

## How to Run the App

1. In the terminal, ensure you are in the project folder with `spell_checker.py`.
2. Execute the application:
   ```bash
   python spell_checker.py
   ```
3. Type your raw text into the top input box and click **Correct Text**. The corrected text will instantly appear in the bottom read-only text area!

## Troubleshooting
- **Missing Background Image?** Don't worry, the app will automatically detect if `floral_bg.png` is missing and gracefully fall back to a matching solid pastel green background.
