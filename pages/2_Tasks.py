import streamlit as st 
import pandas as pd 
from services .task_service import TaskService 
from utils .constants import TASK_PRIORITIES ,TASK_CATEGORIES 
from utils .date_utils import get_today 
from components .sidebar import render_sidebar 

st .set_page_config (page_title ="Tasks - Ihsan Tracker",page_icon ="",layout ="wide")

if not st .session_state .get ('authenticated'):
    st .switch_page ("app.py")

render_sidebar ()

user_id =st .session_state .user_id 

def main ():
    st .title (" Task Management")

    col1 ,col2 =st .columns ([1 ,2 ])

    with col1 :
        st .subheader ("Tambah Task Baru")
        with st .form ("add_task_form"):
            title =st .text_input ("Judul Task")
            desc =st .text_area ("Deskripsi (opsional)")

            c1 ,c2 =st .columns (2 )
            with c1 :
                cat_options ={k :v ['label']for k ,v in TASK_CATEGORIES .items ()}
                category =st .selectbox ("Kategori",options =list (cat_options .keys ()),format_func =lambda x :cat_options [x ])
            with c2 :
                pri_options ={k :v ['label']for k ,v in TASK_PRIORITIES .items ()}
                priority =st .selectbox ("Prioritas",options =list (pri_options .keys ()),format_func =lambda x :pri_options [x ])

            deadline =st .date_input ("Deadline")

            submitted =st .form_submit_button ("Tambah Task",use_container_width =True )
            if submitted :
                success ,msg =TaskService .create_task (user_id ,title ,desc ,priority ,category ,deadline .strftime ('%Y-%m-%d'))
                if success :
                    st .success (msg )
                    st .rerun ()
                else :
                    st .error (msg )

    with col2 :
        st .subheader ("Daftar Task Aktif")
        tasks =TaskService .get_user_tasks (user_id )
        active_tasks =[t for t in tasks if t ['status']in ['pending','in_progress']]

        if not active_tasks :
            st .info ("Belum ada task aktif. Tambahkan task baru!")
        else :
            for task in active_tasks :
                with st .container ():
                    col_t1 ,col_t2 ,col_t3 =st .columns ([3 ,1 ,1 ])
                    with col_t1 :
                        st .markdown (f"**{task ['title']}**")
                        if task ['description']:
                            st .caption (task ['description'])
                    with col_t2 :
                        pri =TASK_PRIORITIES .get (task ['priority'],{})
                        st .markdown (f"<span style='color:{pri .get ('color','#000')}'>{pri .get ('icon','')} {pri .get ('label','')}</span>",unsafe_allow_html =True )
                        st .caption (f"Deadline: {task ['deadline']}")
                    with col_t3 :
                        if st .button ("Selesai",key =f"done_{task ['id']}"):
                            TaskService .complete_task (task ['id'],user_id ,get_today ())
                            st .success ("Task diselesaikan!")
                            st .rerun ()

                    st .markdown ("---")

if __name__ =="__main__":
    main ()
