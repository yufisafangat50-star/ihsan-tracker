import streamlit as st
import os

# Page config must be first
st.set_page_config(
    page_title="Ihsan Tracker",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

from database.db_manager import init_database
from services.auth_service import AuthService

# Initialize database
init_database()

# Load custom CSS
def load_css():
    css_path = os.path.join(os.path.dirname(__file__), 'assets', 'css', 'style.css')
    if os.path.exists(css_path):
        with open(css_path, 'r', encoding='utf-8') as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

load_css()

# Session state initialization
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'user_id' not in st.session_state:
    st.session_state.user_id = None
if 'username' not in st.session_state:
    st.session_state.username = None

def login_page():
    # Use columns to center the login form
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.title("🌙 Ihsan Tracker")
        st.markdown("**Personal Growth Dashboard untuk Produktivitas & Ibadah**")
        st.markdown("---")
        
        st.subheader("Login")
        
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Login", use_container_width=True)
        
        if submit:
            success, msg, user = AuthService.login(username, password)
            if success:
                st.session_state.authenticated = True
                st.session_state.user_id = user['id']
                st.session_state.username = user['username']
                st.success(msg)
                st.rerun()
            else:
                st.error(msg)
                
        st.markdown("---")
        st.markdown("Belum punya akun? Register di bawah ini.")
        
        with st.expander("Register"):
            with st.form("register_form"):
                reg_fullname = st.text_input("Full Name")
                reg_username = st.text_input("Username")
                reg_email = st.text_input("Email")
                reg_pass = st.text_input("Password", type="password")
                reg_submit = st.form_submit_button("Register", use_container_width=True)
                
                if reg_submit:
                    success, msg = AuthService.register(reg_username, reg_email, reg_pass, reg_fullname)
                    if success:
                        st.success(f"{msg}. Silakan login.")
                    else:
                        st.error(msg)

def logout():
    st.session_state.authenticated = False
    st.session_state.user_id = None
    st.session_state.username = None
    st.rerun()

def main():
    if not st.session_state.authenticated:
        login_page()
    else:
        st.switch_page("pages/1_🏠_Dashboard.py")

if __name__ == "__main__":
    main()
