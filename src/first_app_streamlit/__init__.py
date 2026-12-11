from pathlib import Path
import streamlit as st

def main() -> None:
    app_path = Path(__file__).parent / "app.py"
    st.App(app_path).run()