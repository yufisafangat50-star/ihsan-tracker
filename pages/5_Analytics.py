import streamlit as st 
import pandas as pd 
import plotly .graph_objects as go 
import plotly .express as px 
from services .analytics_service import AnalyticsService 
from database .db_manager import fetch_all 
from components .sidebar import render_sidebar 

st .set_page_config (page_title ="Analytics - Ihsan Tracker",page_icon ="",layout ="wide")

if not st .session_state .get ('authenticated'):
    st .switch_page ("app.py")

render_sidebar ()

user_id =st .session_state .user_id 

def get_correlation_data (user_id ):
    query ='''
        SELECT p.score_date, p.score as prod_score, s.score as spirit_score
        FROM productivity_scores p
        JOIN spiritual_scores s ON p.user_id = s.user_id AND p.score_date = s.score_date
        WHERE p.user_id = %s
    '''
    return fetch_all (query ,(user_id ,))

def main ():
    st .title ("Personal Analytics")

    st .subheader ("Tren Mingguan")

    trend_data =AnalyticsService .get_weekly_trend (user_id )
    if trend_data :
        df =pd .DataFrame (trend_data )

        fig =go .Figure ()
        fig .add_trace (go .Scatter (x =df ['date'],y =df ['productivity'],mode ='lines+markers',name ='Productivity',line =dict (color ='#3B82F6')))
        fig .add_trace (go .Scatter (x =df ['date'],y =df ['spiritual'],mode ='lines+markers',name ='Spiritual',line =dict (color ='#22C55E')))
        fig .add_trace (go .Scatter (x =df ['date'],y =df ['ihsan'],mode ='lines+markers',name ='Ihsan Score',line =dict (color ='#333333',width =3 )))

        fig .update_layout (
        title ="Tren Kualitas Diri (7 Hari Terakhir)",
        xaxis_title ="Tanggal",
        yaxis_title ="Score (0-100)",
        yaxis =dict (range =[0 ,105 ]),
        template ="plotly_white",
        legend =dict (orientation ="h",yanchor ="bottom",y =1.02 ,xanchor ="right",x =1 )
        )

        st .plotly_chart (fig ,use_container_width =True )
    else :
        st .info ("Belum ada data cukup untuk menampilkan grafik mingguan.")

    st .markdown ("---")
    st .subheader ("Analitik Korelasi Ihsan")
    st .markdown ("Melihat seberapa besar ibadah harianmu mempengaruhi produktivitas duniawi.")

    corr_data =get_correlation_data (user_id )
    if corr_data and len (corr_data )>1 :
        df_corr =pd .DataFrame (corr_data )

        correlation =df_corr ['spirit_score'].corr (df_corr ['prod_score'])

        col1 ,col2 =st .columns ([1 ,2 ])
        with col1 :
            st .metric (label ="Koefisien Korelasi (Pearson)",value =f"{correlation :.2f}")
            if correlation >0.5 :
                st .success ("Korelasi Positif yang Kuat! Sholat dan ibadahmu terbukti sangat meningkatkan produktivitas harianmu.")
            elif correlation >0 :
                st .info ("Korelasi Positif. Ada hubungan yang baik antara ibadah dan penyelesaian tugasmu.")
            elif correlation <0 :
                st .warning ("Korelasi Negatif. Sepertinya kamu kesulitan menyeimbangkan waktu ibadah dan dunia.")
            else :
                st .write ("Belum terlihat pola korelasi yang jelas.")

        with col2 :
            fig_corr =px .scatter (
            df_corr ,x ='spirit_score',y ='prod_score',
            title ="Spiritual vs Productivity Score",
            labels ={'spirit_score':'Spiritual Score','prod_score':'Productivity Score'}
            )
            fig_corr .update_traces (marker =dict (size =10 ,color ='#1B6B4A'))
            st .plotly_chart (fig_corr ,use_container_width =True )
    else :
        st .info ("Membutuhkan minimal 2 hari data (produktivitas & spiritual) untuk menganalisis korelasi.")

if __name__ =="__main__":
    main ()
