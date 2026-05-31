from models.score_model import ProductivityScoreModel, SpiritualScoreModel
from models.task_model import TaskModel
from models.habit_model import HabitModel, HabitLogModel
from models.prayer_model import PrayerModel
from models.dhikr_model import DhikrModel
from models.tilawah_model import TilawahModel
from utils.constants import (
    TASK_PRIORITIES, PRAYER_STATUSES, WAJIB_PRAYERS, SUNNAH_PRAYERS, 
    PRODUCTIVITY_TASK_WEIGHT, PRODUCTIVITY_HABIT_WEIGHT,
    SPIRITUAL_PRAYER_WEIGHT, SPIRITUAL_SUNNAH_WEIGHT,
    SPIRITUAL_DHIKR_WEIGHT, SPIRITUAL_TILAWAH_WEIGHT,
    IHSAN_PRODUCTIVITY_WEIGHT, IHSAN_SPIRITUAL_WEIGHT, IHSAN_CONSISTENCY_WEIGHT
)

class ScoringService:
    @staticmethod
    def update_productivity_score(user_id, date_str):
        tasks = TaskModel.get_tasks_for_date(user_id, date_str)
        
        total_task_weight = 0
        completed_task_weight = 0
        tasks_total = len(tasks)
        tasks_completed = 0
        
        for task in tasks:
            weight = TASK_PRIORITIES.get(task['priority'], {'weight': 1})['weight']
            total_task_weight += weight
            if task['status'] == 'completed':
                completed_task_weight += weight
                tasks_completed += 1
                
        task_score = (completed_task_weight / total_task_weight * 100) if total_task_weight > 0 else 100.0
        if tasks_total == 0:
            task_score = 0.0
            
        habits = HabitModel.get_habits_by_user(user_id, active_only=True)
        habit_logs = HabitLogModel.get_logs_for_date(user_id, date_str)
        log_dict = {log['habit_id']: log['completed'] for log in habit_logs}
        
        habits_total = len(habits)
        habits_completed = 0
        for habit in habits:
            if log_dict.get(habit['id'], 0):
                habits_completed += 1
                
        habit_score = (habits_completed / habits_total * 100) if habits_total > 0 else 100.0
        if habits_total == 0:
            habit_score = 0.0
            
        # Combine
        if tasks_total == 0 and habits_total > 0:
            final_score = habit_score
        elif habits_total == 0 and tasks_total > 0:
            final_score = task_score
        elif tasks_total == 0 and habits_total == 0:
            final_score = 0.0
        else:
            final_score = (task_score * PRODUCTIVITY_TASK_WEIGHT) + (habit_score * PRODUCTIVITY_HABIT_WEIGHT)
            
        ProductivityScoreModel.save_score(
            user_id, final_score, tasks_completed, tasks_total, 
            habits_completed, habits_total, date_str
        )
        
        # After updating productivity or spiritual, update gamification
        from services.gamification_service import GamificationService
        GamificationService.check_achievements(user_id, date_str)
        
        return final_score

    @staticmethod
    def update_spiritual_score(user_id, date_str):
        prayers = PrayerModel.get_prayers_for_date(user_id, date_str)
        prayer_dict = {p['prayer_name']: p for p in prayers}
        
        # Wajib score (max 100)
        wajib_total_points = 5 * 20 # 5 prayers * 20 points for on_time
        wajib_points = 0
        for w_prayer in WAJIB_PRAYERS:
            p = prayer_dict.get(w_prayer['name'])
            if p:
                wajib_points += PRAYER_STATUSES.get(p['status'], {'points': 0})['points']
        prayer_score = (wajib_points / wajib_total_points) * 100
        
        # Sunnah score
        sunnah_count = 0
        for s_prayer in SUNNAH_PRAYERS:
            p = prayer_dict.get(s_prayer['name'])
            if p and p['status'] in ('on_time', 'late'):
                sunnah_count += 1
        sunnah_score = min(100, (sunnah_count / 3) * 100) # 3 sunnah gives 100%
        
        # Dhikr score
        dhikrs = DhikrModel.get_dhikr_for_date(user_id, date_str)
        dhikr_completed = sum(1 for d in dhikrs if d['is_completed'])
        dhikr_score = (dhikr_completed / 2) * 100
        
        # Tilawah score
        tilawahs = TilawahModel.get_tilawah_for_date(user_id, date_str)
        total_pages = sum(t['page_count'] for t in tilawahs)
        tilawah_score = min(100, (total_pages / 2) * 100) # 2 pages gives 100%
        
        # Combine
        final_score = (
            (prayer_score * SPIRITUAL_PRAYER_WEIGHT) +
            (sunnah_score * SPIRITUAL_SUNNAH_WEIGHT) +
            (dhikr_score * SPIRITUAL_DHIKR_WEIGHT) +
            (tilawah_score * SPIRITUAL_TILAWAH_WEIGHT)
        )
        
        SpiritualScoreModel.save_score(
            user_id, final_score, prayer_score, sunnah_score, 
            dhikr_score, tilawah_score, date_str
        )
        
        from services.gamification_service import GamificationService
        GamificationService.check_achievements(user_id, date_str)
        
        return final_score

    @staticmethod
    def get_ihsan_score(user_id, date_str):
        p_score_obj = ProductivityScoreModel.get_score_for_date(user_id, date_str)
        p_score = p_score_obj['score'] if p_score_obj else 0.0
        
        s_score_obj = SpiritualScoreModel.get_score_for_date(user_id, date_str)
        s_score = s_score_obj['score'] if s_score_obj else 0.0
        
        # Basic consistency (last 7 days average of previous days)
        # Simplified for MVP: just use the two scores for now
        final_score = (p_score * IHSAN_PRODUCTIVITY_WEIGHT) + (s_score * IHSAN_SPIRITUAL_WEIGHT)
        # Assuming Consistency is 100 if both are high
        consistency = min(100, (p_score + s_score) / 2)
        
        ihsan = final_score + (consistency * IHSAN_CONSISTENCY_WEIGHT)
        return min(100.0, ihsan)
