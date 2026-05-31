import streamlit as st
from services.spiritual_service import SpiritualService
from utils.constants import WAJIB_PRAYERS, SUNNAH_PRAYERS, DHIKR_TYPES, PRAYER_STATUSES
from utils.date_utils import get_today
from components.sidebar import render_sidebar

st.set_page_config(page_title="Spiritual - Ihsan Tracker", page_icon="🕌", layout="wide")

if not st.session_state.get('authenticated'):
    st.switch_page("app.py")

render_sidebar()

user_id = st.session_state.user_id

def main():
    st.title("🕌 Spiritual Tracker")
    today = get_today()
    
    st.markdown(f"**Tanggal:** {today}")
    st.markdown("---")
    
    status = SpiritualService.get_daily_spiritual_status(user_id, today)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Sholat Wajib")
        for prayer in WAJIB_PRAYERS:
            with st.container():
                c1, c2 = st.columns([1, 2])
                with c1:
                    st.markdown(f"{prayer['icon']} **{prayer['label']}**")
                with c2:
                    current_status = status['prayers'].get(prayer['name'], {}).get('status', 'missed')
                    opts = list(PRAYER_STATUSES.keys())
                    
                    # Convert to index for selectbox
                    idx = opts.index(current_status) if current_status in opts else 2
                    
                    new_val = st.selectbox(
                        "Status", 
                        opts, 
                        index=idx, 
                        key=f"wajib_{prayer['name']}",
                        format_func=lambda x: PRAYER_STATUSES[x]['label'],
                        label_visibility="collapsed"
                    )
                    
                    if new_val != current_status:
                        SpiritualService.log_prayer(user_id, prayer['name'], 'wajib', new_val, today)
                        st.rerun()
                st.markdown("---")
                
    with col2:
        st.subheader("Dzikir")
        for dhikr in DHIKR_TYPES:
            with st.container():
                c1, c2 = st.columns([2, 1])
                with c1:
                    st.markdown(f"{dhikr['icon']} **{dhikr['label']}**")
                with c2:
                    current = status['dhikrs'].get(dhikr['type'], {}).get('is_completed', False)
                    checked = st.checkbox("Selesai", value=current, key=f"dhikr_{dhikr['type']}")
                    if checked != current:
                        SpiritualService.log_dhikr(user_id, dhikr['type'], checked, today)
                        st.rerun()
            st.markdown("---")
            
        st.subheader("Tilawah")
        with st.form("tilawah_form"):
            surah = st.text_input("Surah")
            p_count = st.number_input("Jumlah Halaman", min_value=0.0, step=0.5)
            duration = st.number_input("Durasi (menit)", min_value=0, step=5)
            
            if st.form_submit_button("Simpan Tilawah", use_container_width=True):
                if p_count > 0 or duration > 0:
                    SpiritualService.log_tilawah(user_id, surah, p_count, 0, duration, today)
                    st.success("Tilawah berhasil dicatat")
                    st.rerun()
                else:
                    st.error("Masukkan minimal jumlah halaman atau durasi")

if __name__ == "__main__":
    main()
