import streamlit as st
import json
import os
from textblob import TextBlob

# Page configuration
st.set_page_config(
    page_title="Floral Spell Checker",
    page_icon="🍀",
    layout="centered"
)

# Custom CSS for Floral Theme
st.markdown("""
    <style>
    .main {
        background-color: #e2f0cb;
    }
    .stTextArea textarea {
        background-color: #fffdd0 ! literacy;
        color: #4F7942;
        font-family: 'Segoe UI', serif;
    }
    .stButton>button {
        background-color: #4F7942;
        color: #fffdd0;
        border-radius: 10px;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #b5e7a0;
        color: #4F7942;
    }
    h1 {
        color: #4F7942;
        text-align: center;
        font-family: 'Segoe UI', sans-serif;
    }
    .corrected-box {
        background-color: #fffdd0;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #4F7942;
        color: #333333;
    }
    </style>
    """, unsafe_allow_stdio=True, unsafe_allow_html=True)

def json_parsing_engine(original_text, corrected_text):
    """
    Simulates a 'JSON Parsing Engine' by mapping corrected words.
    """
    original_words = original_text.split()
    corrected_words = corrected_text.split()
    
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
    
    return json_like_dict

def main():
    st.markdown("<h1>Automated Grammar & Spell Checker</h1>", unsafe_allow_html=True)
    
    st.write("### Enter Raw Text:")
    raw_text = st.text_area("Input area", label_visibility="collapsed", height=200)
    
    if st.button("Correct Text"):
        if not raw_text:
            st.warning("Please enter some text to correct.")
            return
            
        try:
            # Core Logic: Use TextBlob for spelling correction
            blob = TextBlob(raw_text)
            corrected_blob = blob.correct()
            corrected_text = str(corrected_blob)
            
            # JSON Engine mapping
            result_json = json_parsing_engine(raw_text, corrected_text)
            
            st.write("### Corrected Results:")
            st.markdown(f'<div class="corrected-box">{corrected_text}</div>', unsafe_allow_html=True)
            
            with st.expander("Show JSON Parsing Engine Output"):
                st.json(result_json)
                
        except Exception as e:
            st.error(f"An error occurred during correction: {str(e)}")

if __name__ == "__main__":
    main()
