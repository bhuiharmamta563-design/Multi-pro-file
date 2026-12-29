
from pathlib import Path
import streamlit as st

st.set_page_config(layout="wide")
html = Path("index.html").read_text(encoding="utf-8")
st.iframe(html, height=800)
