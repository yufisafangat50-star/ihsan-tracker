import streamlit as st 
import datetime 
from models .muhasabah_model import MuhasabahModel 
from components .sidebar import render_sidebar 
from utils .date_utils import get_today ,format_date_display 

st .set_page_config (page_title ="Muhasabah - Ihsan Tracker",page_icon ="",layout ="wide")

if not st .session_state .get ('authenticated'):
    st .switch_page ("app.py")

render_sidebar ()

user_id =st .session_state .user_id 
today =get_today ()

def main ():
    st .title ("Jurnal Muhasabah Harian")
    st .markdown (f"**Tanggal: {format_date_display (today )}**")
    st .markdown ("Luangkan waktu sejenak untuk bersyukur dan mengevaluasi diri.")

    col1 ,col2 =st .columns ([2 ,1 ])

    with col1 :
        st .subheader ("Catatan Hari Ini")


        existing_log =MuhasabahModel .get_log_by_date (user_id ,today )

        default_gratitude =existing_log ['gratitude']if existing_log and existing_log ['gratitude']else ""
        default_improvement =existing_log ['improvement']if existing_log and existing_log ['improvement']else ""

        with st .form ("muhasabah_form"):
            gratitude =st .text_area (
            "Apa yang paling Anda syukuri hari ini?",
            value =default_gratitude ,
            height =150 ,
            placeholder ="Misal: Alhamdulillah hari ini bisa menyelesaikan semua tugas pekerjaan..."
            )

            improvement =st .text_area (
            "Apa yang bisa diperbaiki untuk esok hari?",
            value =default_improvement ,
            height =150 ,
            placeholder ="Misal: Kurangi menunda-nunda waktu sholat, lebih sabar..."
            )

            submit =st .form_submit_button ("Simpan Jurnal",use_container_width =True )

            if submit :
                if gratitude .strip ()or improvement .strip ():
                    success =MuhasabahModel .save_log (user_id ,today ,gratitude ,improvement )
                    if success :
                        st .success ("Jurnal berhasil disimpan!")
                        st .rerun ()
                    else :
                        st .error ("Gagal menyimpan jurnal.")
                else :
                    st .warning ("Mohon isi setidaknya satu kolom refleksi.")

    with col2 :
        st .subheader ("Riwayat Sebelumnya")
        recent_logs =MuhasabahModel .get_logs_by_user (user_id ,limit =5 )

        if not recent_logs :
            st .info ("Belum ada riwayat muhasabah.")
        else :
            for log in recent_logs :
                if log ['log_date']==today :
                    continue 
                with st .expander (f"{log ['log_date']}"):
                    st .markdown ("**Syukur:**")
                    st .write (log ['gratitude']or "-")
                    st .markdown ("**Perbaikan:**")
                    st .write (log ['improvement']or "-")

if __name__ =="__main__":
    main ()
