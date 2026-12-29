import html
import streamlit as st

def render_radar(label="LOCAL RECONNAISSANCE RADAR"):
    safe_label=html.escape(str(label))
    st.markdown(f'<div class="radar-wrap"><div class="radar"></div><div class="radar-label">{safe_label}</div></div>',unsafe_allow_html=True)
