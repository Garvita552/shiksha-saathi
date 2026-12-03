"""Shiksha Saathi - Streamlit wrapper.

The interface (bilingual UI, slides, quiz, voice, sharing) is a self-contained
HTML/CSS/JS page in assets/shiksha_saathi.html. This file serves it inside
Streamlit so it can be deployed on Streamlit Community Cloud.
"""
import os
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Shiksha Saathi – शिक्षा साथी",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove Streamlit's own chrome so the app fills the screen.
st.markdown(
    """
    <style>
      #MainMenu, footer, header[data-testid="stHeader"] {display: none;}
      .block-container, [data-testid="stMainBlockContainer"] {
        padding: 0 !important;
        max-width: 100% !important;
      }
      iframe {
        display: block;
        width: 100% !important;
        height: 100vh !important;
        height: 100dvh !important;
        border: none !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)


def get_app_url() -> str:
    """Public URL used in WhatsApp/SMS share messages (optional)."""
    url = os.environ.get("APP_URL", "")
    if not url:
        try:
            url = st.secrets.get("APP_URL", "")
        except Exception:
            url = ""
    return url


html_path = Path(__file__).parent / "assets" / "shiksha_saathi.html"
html = html_path.read_text(encoding="utf-8").replace("__APP_URL__", get_app_url())

components.html(html, height=900, scrolling=True)
