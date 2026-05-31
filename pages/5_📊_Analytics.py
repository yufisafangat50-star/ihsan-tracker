import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from services.analytics_service import AnalyticsService
from components.sidebar import render_sidebar

st.set_page_config(page_title="Analytics - Ihsan Tracker", page_icon="📊", layout="wide")

if not st.session_state.get('authenticated'):
    st.switch_page("app.py")

render_sidebar()

user_id = st.session_state.user_id

def main():
    st.title("📊 Personal Analytics")
    
    st.subheader("Tren Mingguan")
    
    trend_data = AnalyticsService.get_weekly_trend(user_id)
    if trend_data:
        df = pd.DataFrame(trend_data)
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df['date'], y=df['productivity'], mode='lines+markers', name='Productivity', line=dict(color='#3B82F6')))
        fig.add_trace(go.Scatter(x=df['date'], y=df['spiritual'], mode='lines+markers', name='Spiritual', line=dict(color='#22C55E')))
        fig.add_trace(go.Scatter(x=df['date'], y=df['ihsan'], mode='lines+markers', name='Ihsan Score', line=dict(color='#D4A84B', width=3)))
        
        fig.update_layout(
            title="Tren Kualitas Diri (7 Hari Terakhir)",
            xaxis_title="Tanggal",
            yaxis_title="Score (0-100)",
            yaxis=dict(range=[0, 105]),
            template="plotly_white",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Belum ada data cukup untuk menampilkan grafik.")
        
    st.markdown("---")
    st.info("Fitur Analytics yang lebih detail akan hadir pada Phase 2.")

if __name__ == "__main__":
    main()
