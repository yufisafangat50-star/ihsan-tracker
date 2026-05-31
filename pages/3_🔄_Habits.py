import streamlit as st
from services.habit_service import HabitService
from utils.date_utils import get_today
from components.sidebar import render_sidebar

st.set_page_config(page_title="Habits - Ihsan Tracker", page_icon="🔄", layout="wide")

if not st.session_state.get('authenticated'):
    st.switch_page("app.py")

render_sidebar()

user_id = st.session_state.user_id

def main():
    st.title("🔄 Habit Tracker")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Tambah Habit Baru")
        with st.form("add_habit_form"):
            name = st.text_input("Nama Habit")
            desc = st.text_area("Deskripsi (opsional)")
            
            c1, c2 = st.columns(2)
            with c1:
                frequency = st.selectbox("Frekuensi", ["daily", "weekly"])
            with c2:
                target = st.number_input("Target per Hari", min_value=1, value=1)
                
            icon = st.text_input("Icon (Emoji)", value="✅")
            color = st.color_picker("Warna Label", value="#4CAF50")
            
            submitted = st.form_submit_button("Tambah Habit", use_container_width=True)
            if submitted:
                success, msg = HabitService.create_habit(user_id, name, desc, frequency, target, icon, color)
                if success:
                    st.success(msg)
                    st.rerun()
                else:
                    st.error(msg)
                    
    with col2:
        st.subheader("Check-in Hari Ini")
        habits = HabitService.get_user_habits(user_id)
        today = get_today()
        
        if not habits:
            st.info("Belum ada habit yang dibuat.")
        else:
            for habit in habits:
                # We need to fetch logs for today to show status
                from models.habit_model import HabitLogModel
                logs = HabitLogModel.get_logs_for_date(user_id, today)
                is_completed = False
                for log in logs:
                    if log['habit_id'] == habit['id']:
                        is_completed = bool(log['completed'])
                        
                with st.container():
                    c_h1, c_h2 = st.columns([3, 1])
                    with c_h1:
                        st.markdown(f"<span style='color:{habit['color']}'>{habit['icon']}</span> **{habit['name']}**", unsafe_allow_html=True)
                        if habit['description']:
                            st.caption(habit['description'])
                    with c_h2:
                        checked = st.checkbox("Selesai", value=is_completed, key=f"habit_{habit['id']}")
                        if checked != is_completed:
                            HabitService.log_habit(habit['id'], user_id, today, checked)
                            st.rerun()
                    st.markdown("---")

if __name__ == "__main__":
    main()
