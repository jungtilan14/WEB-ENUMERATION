import streamlit as st

def show_boot():
    if st.session_state.get("boot_complete",False): return False
    st.markdown('<div class="boot"><div style="font:600 16px Orbitron;color:#39ff88">WEB ENUMERATION X</div><div>LOCAL RECONNAISSANCE WORKSPACE</div><div>Interface assets loaded. Scanner modules available.</div><div style="color:#8296a5">No network assessment has been started.</div></div>',unsafe_allow_html=True)
    if st.button("ENTER CONSOLE / SKIP INTRO",type="primary"):
        st.session_state.boot_complete=True; st.rerun()
    return True
