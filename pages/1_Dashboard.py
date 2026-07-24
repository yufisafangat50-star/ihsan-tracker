import streamlit as st 
import datetime 
import requests 
import pandas as pd 
import plotly .express as px 
from services .analytics_service import AnalyticsService 
from services .task_service import TaskService 
from utils .date_utils import get_today ,format_date_display 
from utils .helpers import get_greeting ,format_score ,get_ihsan_level ,get_score_color 
from components .metric_card import render_metric_card 
from components .sidebar import render_sidebar 
import sys 
import os 

sys .path .append (os .path .dirname (os .path .dirname (os .path .abspath (__file__ ))))

st .set_page_config (page_title ="Dashboard - Ihsan Tracker",page_icon ="",layout ="wide")

if not st .session_state .get ('authenticated'):
    st .switch_page ("app.py")

render_sidebar ()

@st .cache_data (ttl =3600 )
def get_prayer_times (city ="Jakarta",country ="Indonesia"):
    try :
        url =f"http://api.aladhan.com/v1/timingsByCity?city={city }&country={country }&method=11"
        response =requests .get (url )
        if response .status_code ==200 :
            data =response .json ()['data']['timings']
            return {
            'Fajr':data ['Fajr'],
            'Dhuhr':data ['Dhuhr'],
            'Asr':data ['Asr'],
            'Maghrib':data ['Maghrib'],
            'Isha':data ['Isha']
            }
    except Exception as e :
        pass 
    return None 

def main ():
    st .title (f"{get_greeting ()}, {st .session_state .username }!")
    today =get_today ()
    st .markdown (f"**{format_date_display (today )}**")

    if st .button ("Refresh Dashboard"):
        st .rerun ()

    st .markdown ("---")

    summary =AnalyticsService .get_dashboard_summary (st .session_state .user_id ,today )

    col1 ,col2 ,col3 ,col4 =st .columns (4 )

    with col1 :
        ihsan_score =summary ['ihsan_score']
        level =get_ihsan_level (ihsan_score )
        color =get_score_color (ihsan_score )
        render_metric_card ("Ihsan Score",format_score (ihsan_score ),f"Level: {level ['title']}","",color )

    with col2 :
        prod_score =summary ['productivity_score']
        render_metric_card ("Productivity Score",format_score (prod_score ),f"{summary ['tasks_completed']}/{summary ['tasks_total']} Tasks","",get_score_color (prod_score ))

    with col3 :
        spirit_score =summary ['spiritual_score']
        render_metric_card ("Spiritual Score",format_score (spirit_score ),"Overall Ibadah","",get_score_color (spirit_score ))

    with col4 :

        render_metric_card ("Active Streak","0 Hari","Istiqomah","","#F59E0B")

    st .markdown ("---")

    col_left ,col_right =st .columns ([2 ,1 ])

    with col_left :
        st .subheader ("Tasks Hari Ini")
        tasks =TaskService .get_user_tasks (st .session_state .user_id )
        active_tasks =[t for t in tasks if t ['status']in ['pending','in_progress']]

        if not active_tasks :
            st .info ("Belum ada task aktif. Tambahkan di menu Tasks.")
        else :
            for task in active_tasks [:5 ]:
                col_t1 ,col_t2 =st .columns ([4 ,1 ])
                with col_t1 :
                    st .markdown (f"**{task ['title']}** - {task ['priority'].capitalize ()}")
                with col_t2 :
                    if st .button ("Selesai",key =f"dash_done_{task ['id']}"):
                        TaskService .complete_task (task ['id'],st .session_state .user_id ,get_today ())
                        st .rerun ()
                st .markdown ("---")


        st .subheader ("Konsistensi 14 Hari Terakhir")
        from database .db_manager import fetch_all 
        query ="SELECT score_date, score FROM productivity_scores WHERE user_id = %s ORDER BY score_date DESC LIMIT 14"
        recent_scores =fetch_all (query ,(st .session_state .user_id ,))
        if recent_scores :
            df =pd .DataFrame (recent_scores )
            df ['score_date']=pd .to_datetime (df ['score_date'])
            df =df .sort_values ('score_date')
            fig =px .bar (df ,x ='score_date',y ='score',title ="Trend Produktivitas",color_discrete_sequence =['#1B6B4A'])
            st .plotly_chart (fig ,use_container_width =True )
        else :
            st .info ("Belum ada data konsistensi.")

    with col_right :
        st .subheader ("Jadwal Sholat (Jakarta)")
        prayer_times =get_prayer_times ()
        if prayer_times :
            for prayer ,p_time in prayer_times .items ():
                st .markdown (f"**{prayer }**: {p_time }")


            now =datetime .datetime .now ()
            current_time =now .strftime ("%H:%M")
            for prayer ,p_time in prayer_times .items ():
                if current_time ==p_time :
                    st .error (f"Waktunya sholat {prayer }!")
        else :
            st .warning ("Gagal mengambil jadwal sholat.")

if __name__ =="__main__":
    main ()
