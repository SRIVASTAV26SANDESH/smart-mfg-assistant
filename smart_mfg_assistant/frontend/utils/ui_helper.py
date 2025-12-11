import streamlit as st
import os

def inject_custom_css():
    # Robust path finding
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # styles.css is in the parent 'frontend' directory (one level up from 'utils')
    css_path = os.path.join(os.path.dirname(current_dir), "styles.css")
    
    try:
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.error(f"Styles not found at {css_path}")
