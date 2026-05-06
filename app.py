import streamlit as st

st.set_page_config(page_title="AI Unit 3", layout="wide")

with open("ai_unit3.html", "r", encoding="utf-8") as f:
    html_content = f.read()

st.components.v1.html(html_content, height=1000, scrolling=True)
