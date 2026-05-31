import streamlit as st
from services.analytics_service import AnalyticsService
from utils.date_utils import get_today, format_date_display
from utils.helpers import get_greeting, format_score, get_ihsan_level, get_score_color
from components.metric_card import render_metric_card
from components.sidebar import render_sidebar
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

st.set_page_config(page_title="Dashboard - Ihsan Tracker", page_icon="🏠", layout="wide")

if not st.session_state.get('authenticated'):
    st.switch_page("app.py")

render_sidebar()

def main():
    st.title(f"{get_greeting()}, {st.session_state.username}! 👋")
    today = get_today()
    st.markdown(f"**{format_date_display(today)}**")
    
    # Refresh button
    if st.button("🔄 Refresh Dashboard"):
        st.rerun()

    st.markdown("---")
    
    # 1. Scores Row
    summary = AnalyticsService.get_dashboard_summary(st.session_state.user_id, today)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        ihsan_score = summary['ihsan_score']
        level = get_ihsan_level(ihsan_score)
        color = get_score_color(ihsan_score)
        render_metric_card("Ihsan Score", format_score(ihsan_score), f"Level: {level['title']} {level['stars']}", "🌟", color)
        
    with col2:
        prod_score = summary['productivity_score']
        render_metric_card("Productivity Score", format_score(prod_score), f"{summary['tasks_completed']}/{summary['tasks_total']} Tasks", "⚡", get_score_color(prod_score))
        
    with col3:
        spirit_score = summary['spiritual_score']
        render_metric_card("Spiritual Score", format_score(spirit_score), "Overall Ibadah", "🕌", get_score_color(spirit_score))
        
    with col4:
        # Example streak - simplified
        render_metric_card("Active Streak", "0 Hari", "Istiqomah", "🔥", "#F59E0B")
        
    st.markdown("---")
    
    # Split remaining content
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.subheader("Progress Hari Ini")
        st.info("Fitur Progress detail akan ditambahkan di update selanjutnya.")
        # You could list today's tasks here
        
    with col_right:
        st.subheader("Sholat Wajib")
        st.info("Status sholat hari ini.")

if __name__ == "__main__":
    main()
