import streamlit as st

def render_sidebar():
    if st.session_state.get('authenticated'):
        st.sidebar.title(f"👋 Halo, {st.session_state.username}")
        st.sidebar.markdown("---")
        
        # Spacer
        for _ in range(5):
            st.sidebar.write("")
            
        if st.sidebar.button("🚪 Logout", use_container_width=True):
            st.session_state.authenticated = False
            st.session_state.user_id = None
            st.session_state.username = None
            st.switch_page("app.py")
