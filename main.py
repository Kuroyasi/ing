from __future__ import annotations

import base64
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
HTML_FILE = APP_DIR / "index.html"
PROFILE_FILE = APP_DIR / "assets" / "profile.jpg"

st.set_page_config(
    page_title="모바일 신분증 데모",
    page_icon="📱",
    layout="centered",
    initial_sidebar_state="collapsed",
)


def build_page() -> str:
    """Embed the bundled default photo into the current HTML page."""
    page = HTML_FILE.read_text(encoding="utf-8-sig")
    image_data = base64.b64encode(PROFILE_FILE.read_bytes()).decode("ascii")
    image_uri = f"data:image/jpeg;base64,{image_data}"
    image_src = 'src="assets/profile.jpg"'
    if image_src not in page:
        raise RuntimeError("The default profile photo reference was not found in index.html")
    return page.replace(image_src, f'src="{image_uri}"', 1)


st.iframe(
    build_page(),
    width="stretch",
    height="content",
    alt="모바일 신분증 데모 화면",
)
