
import streamlit as st
from pathlib import Path
import base64

from data import (
    PERSONAL_INFO,
    SKILLS,
    PROJECTS,
    EDUCATION,
    CERTIFICATES,
    EXPERIENCE
)

from styles import load_css


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Mohammed Faseeh Ahmed | AI Developer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================
# LOAD THEME
# =====================================

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

st.markdown(
    load_css(st.session_state.dark_mode),
    unsafe_allow_html=True
)


# =====================================
# HELPER FUNCTIONS
# =====================================

def section_heading(title, subtitle=""):

    st.markdown(
        f"""
        <div class="section-heading">{title}</div>
        <div class="section-subtitle">{subtitle}</div>
        """,
        unsafe_allow_html=True
    )


def show_image(image_path, caption=None):

    path = Path(image_path)

    if path.exists():
        st.image(
            str(path),
            caption=caption,
            use_container_width=True
        )


def show_pdf(pdf_path):

    path = Path(pdf_path)

    if not path.exists():
        st.warning("Certificate PDF file not found.")
        return

    with open(path, "rb") as pdf_file:
        pdf_bytes = pdf_file.read()

    base64_pdf = base64.b64encode(pdf_bytes).decode("utf-8")

    pdf_html = f"""
        <iframe
            src="data:application/pdf;base64,{base64_pdf}"
            width="100%"
            height="650"
            style="border: none;"
            type="application/pdf">
        </iframe>
    """

    st.components.v1.html(
        pdf_html,
        height=670,
        scrolling=True
