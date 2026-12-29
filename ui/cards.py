import streamlit as st

def module_card(title,description,key,default=True,icon="[+]"):
    with st.container(border=True):
        st.markdown(f'<div class="module-title">{icon} {title}</div><div class="module-desc">{description}</div>',unsafe_allow_html=True)
        return st.toggle("Enabled",value=default,key=key,label_visibility="collapsed")
