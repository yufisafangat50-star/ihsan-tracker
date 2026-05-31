from services.scoring_service import ScoringService
from models.score_model import ProductivityScoreModel, SpiritualScoreModel
from models.habit_model import HabitLogModel, HabitModel
from utils.date_utils import get_last_n_days

class AnalyticsService:
    @staticmethod
    def get_dashboard_summary(user_id, date_str):
        p_score_obj = ProductivityScoreModel.get_score_for_date(user_id, date_str)
        s_score_obj = SpiritualScoreModel.get_score_for_date(user_id, date_str)
        ihsan_score = ScoringService.get_ihsan_score(user_id, date_str)
        
        return {
            'productivity_score': p_score_obj['score'] if p_score_obj else 0.0,
            'spiritual_score': s_score_obj['score'] if s_score_obj else 0.0,
            'ihsan_score': ihsan_score,
            'tasks_completed': p_score_obj['tasks_completed'] if p_score_obj else 0,
            'tasks_total': p_score_obj['tasks_total'] if p_score_obj else 0,
        }

    @staticmethod
    def get_weekly_trend(user_id):
        dates = get_last_n_days(7)
        start_date, end_date = dates[0], dates[-1]
        
        p_scores = ProductivityScoreModel.get_scores_for_range(user_id, start_date, end_date)
        s_scores = SpiritualScoreModel.get_scores_for_range(user_id, start_date, end_date)
        
        p_dict = {s['score_date']: s['score'] for s in p_scores}
        s_dict = {s['score_date']: s['score'] for s in s_scores}
        
        result = []
        for d in dates:
            p = p_dict.get(d, 0)
            s = s_dict.get(d, 0)
            result.append({
                'date': d,
                'productivity': p,
                'spiritual': s,
                'ihsan': (p * 0.4) + (s * 0.45) # simplified
            })
            
        return result
