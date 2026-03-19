import tkinter as tk
from tkinter import scrolledtext, messagebox
import json
import os

try:
    import textblob
    from textblob import TextBlob
except ImportError:
    raise ImportError("TextBlob is not installed. Please run: pip install textblob")

class SpellCheckerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Floral Local Spell Checker")
        self.root.geometry("850x650")
        
        # Floral Theme Color Palette
        self.pastel_green = "#e2f0cb"  # Soft pastel green background
        self.cream = "#fffdd0"        # Cream widget background
        self.dark_green = "#4F7942"   # Text/Button color for contrast
        self.accent_green = "#b5e7a0" # Deeper green for accents
        
        self.setup_background()
        self.setup_ui()

    def setup_background(self):
        """
        Sets up the background image. If the image doesn't exist,
        falls back to a solid pastel green background.
        """
        # We look for a file named 'floral_bg.png' in the current directory
        bg_image_path = os.path.join(os.path.dirname(__file__), "floral_bg.png")
        
        # Implement background image using tk.Label and .place(relwidth=1, relheight=1)
        self.bg_label = tk.Label(self.root)
        self.bg_label.place(relwidth=1, relheight=1)
        
        if os.path.exists(bg_image_path):
            try:
                self.bg_image = tk.PhotoImage(file=bg_image_path)
                self.bg_label.config(image=self.bg_image)
            except Exception as e:
                print(f"Warning: Could not load the image '{bg_image_path}'. Error: {e}")
                self._apply_fallback_background()
        else:
            print(f"Background image '{bg_image_path}' not found. Using solid colour fallback.")
            self._apply_fallback_background()

    def _apply_fallback_background(self):
        """Applies a solid pastel green background as fallback."""
        self.root.configure(bg=self.pastel_green)
        self.bg_label.config(bg=self.pastel_green)

    def setup_ui(self):
        """Sets up the UI widgets using the floral color palette."""
        # Main Container (using standard frames to overlay the background nicely)
        main_frame = tk.Frame(self.root, bg=self.pastel_green, bd=2, relief=tk.RIDGE)
        # We place the main frame somewhat centrally allowing the background to show around it
        main_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.85, relheight=0.85)
        
        # Title
        title_lbl = tk.Label(main_frame, text="Automated Grammar & Spell Checker", 
                             font=("Segoe UI", 20, "bold"), bg=self.pastel_green, fg=self.dark_green)
        title_lbl.pack(pady=(20, 10))

        # Input Area
        input_container = tk.Frame(main_frame, bg=self.pastel_green)
        input_container.pack(fill=tk.BOTH, expand=True, padx=30, pady=5)
        
        input_lbl = tk.Label(input_container, text="Enter Raw Text:", font=("Segoe UI", 12, "bold"), 
                             bg=self.pastel_green, fg=self.dark_green)
        input_lbl.pack(anchor="w", pady=(0, 5))
        
        self.input_area = scrolledtext.ScrolledText(input_container, height=7, font=("Segoe UI", 11), 
                                                    bg=self.cream, fg="#333333", insertbackground=self.dark_green)
        self.input_area.pack(fill=tk.BOTH, expand=True)

        # Correct Text Button
        self.correct_btn = tk.Button(main_frame, text="Correct Text", font=("Segoe UI", 14, "bold"), 
                                     bg=self.dark_green, fg=self.cream, activebackground=self.accent_green,
                                     activeforeground=self.dark_green, cursor="hand2", 
                                     command=self.process_text, relief=tk.FLAT, padx=20, pady=5)
        self.correct_btn.pack(pady=15)

        # Output Area
        output_container = tk.Frame(main_frame, bg=self.pastel_green)
        output_container.pack(fill=tk.BOTH, expand=True, padx=30, pady=(5, 20))
        
        output_lbl = tk.Label(output_container, text="Corrected Results:", font=("Segoe UI", 12, "bold"), 
                              bg=self.pastel_green, fg=self.dark_green)
        output_lbl.pack(anchor="w", pady=(0, 5))
        
        # Output is read-only initially
        self.output_area = scrolledtext.ScrolledText(output_container, height=7, font=("Segoe UI", 11), 
                                                     bg=self.cream, fg="#333333", state=tk.DISABLED)
        self.output_area.pack(fill=tk.BOTH, expand=True)

    def json_parsing_engine(self, original_text, corrected_text):
        """
        Simulates a 'JSON Parsing Engine' by taking the corrected words and 
        mapping them into a Python Dictionary (JSON-like structure).
        """
        # Split text into words (simplified whitespace split)
        original_words = original_text.split()
        corrected_words = corrected_text.split()
        
        # Handle cases where lengths might differ (though TextBlob's correct() usually matches 1:1)
        # We zip them using the longest length, keeping None if lengths differ
        max_len = max(len(original_words), len(corrected_words))
        original_words += [""] * (max_len - len(original_words))
        corrected_words += [""] * (max_len - len(corrected_words))
        
        word_mappings = []
        for orig, corr in zip(original_words, corrected_words):
            word_mappings.append({
                "original_word": orig,
                "corrected_word": corr,
                "was_changed": orig != corr
            })
            
        json_like_dict = {
            "status": "success",
            "metadata": {
                "original_length": len(original_text),
                "corrected_length": len(corrected_text),
            },
            "word_map": word_mappings,
            "final_output": corrected_text
        }
        
        # Display the JSON output to the console to simulate "engine" processing
        print("\n--- JSON Parsing Engine Output ---")
        print(json.dumps(json_like_dict, indent=4))
        print("----------------------------------\n")
        
        return json_like_dict

    def process_text(self):
        """Handles the text correction workflow."""
        raw_text = self.input_area.get("1.0", tk.END).strip()
        
        if not raw_text:
            messagebox.showwarning("Empty Input", "Please enter some text to correct.")
            return
            
        try:
            # 1. Core Logic: Use TextBlob for spelling correction
            blob = TextBlob(raw_text)
            corrected_blob = blob.correct()
            corrected_text = str(corrected_blob)
            
            # 2. JSON Handling: Run the simulated JSON engine
            self.json_parsing_engine(raw_text, corrected_text)
            
            # 3. Output features: Update the read-only output area
            self.output_area.config(state=tk.NORMAL)  # Enable to modify text
            self.output_area.delete("1.0", tk.END)
            self.output_area.insert(tk.END, corrected_text)
            self.output_area.config(state=tk.DISABLED) # Set back to read-only
            
        except Exception as e:
            messagebox.showerror("Processing Error", f"An error occurred during correction:\n{str(e)}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SpellCheckerApp(root)
    root.mainloop()
