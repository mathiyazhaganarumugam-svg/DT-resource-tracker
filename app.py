import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="DT(eBook) - Productivity Tracker",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hide default Streamlit padding/header so full-screen app looks clean
st.markdown(
    """
    <style>
        .block-container { padding: 0rem !important; max-width: 100% !important; }
        header, footer, #MainMenu { visibility: hidden; }
        iframe { border: none !important; }
    </style>
    """,
    unsafe_allow_html=True
)

with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

components.html(html_code, height=960, scrolling=True)
