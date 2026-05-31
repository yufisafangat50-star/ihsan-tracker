from models.prayer_model import PrayerModel
from models.dhikr_model import DhikrModel
from models.tilawah_model import TilawahModel
from services.scoring_service import ScoringService
from utils.constants import WAJIB_PRAYERS, SUNNAH_PRAYERS, DHIKR_TYPES

class SpiritualService:
    @staticmethod
    def log_prayer(user_id, prayer_name, prayer_type, status, date_str):
        PrayerModel.log_prayer(user_id, prayer_name, prayer_type, status, date_str)
        ScoringService.update_spiritual_score(user_id, date_str)
        return True
        
    @staticmethod
    def log_dhikr(user_id, dhikr_type, is_completed, date_str):
        DhikrModel.log_dhikr(user_id, dhikr_type, is_completed, date_str)
        ScoringService.update_spiritual_score(user_id, date_str)
        return True
        
    @staticmethod
    def log_tilawah(user_id, surah_name, page_count, ayah_count, duration, date_str, notes=None):
        TilawahModel.log_tilawah(user_id, surah_name, page_count, ayah_count, duration, date_str, notes)
        ScoringService.update_spiritual_score(user_id, date_str)
        return True
        
    @staticmethod
    def get_daily_spiritual_status(user_id, date_str):
        prayers = PrayerModel.get_prayers_for_date(user_id, date_str)
        dhikrs = DhikrModel.get_dhikr_for_date(user_id, date_str)
        tilawahs = TilawahModel.get_tilawah_for_date(user_id, date_str)
        
        prayer_dict = {p['prayer_name']: p for p in prayers}
        dhikr_dict = {d['dhikr_type']: d for d in dhikrs}
        
        return {
            'prayers': prayer_dict,
            'dhikrs': dhikr_dict,
            'tilawahs': tilawahs
        }
