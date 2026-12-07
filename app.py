import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="DT(eBook) - Productivity Tracker",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown(
    """
    <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], .main {
            margin: 0 !important;
            padding: 0 !important;
            height: 100dvh !important;
            overflow: hidden !important;
            background-color: #f1f5f9 !important;
        }
        [data-testid="stMainBlockContainer"], .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
            height: 100dvh !important;
        }
        [data-testid="stVerticalBlock"] {
            gap: 0 !important;
        }
        [data-testid="stElementContainer"]:first-child {
            display: none !important;
        }
        header, footer, #MainMenu, [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"] {
            display: none !important;
        }
        iframe {
            width: 100vw !important;
            height: 100dvh !important;
            border: none !important;
            display: block !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)

with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

components.html(html_code, height=900, scrolling=True)
