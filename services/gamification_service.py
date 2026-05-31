from models.achievement_model import AchievementModel
from models.task_model import TaskModel
from models.habit_model import HabitLogModel, HabitModel
from utils.constants import ACHIEVEMENTS

class GamificationService:
    @staticmethod
    def check_achievements(user_id, date_str):
        # Very basic achievement checking for MVP
        achievements_dict = {a['key']: a for a in ACHIEVEMENTS}
        
        # 1. Task first
        completed_tasks = TaskModel.get_completed_count(user_id)
        if completed_tasks >= 1:
            GamificationService._grant(user_id, 'task_first', achievements_dict['task_first'])
        if completed_tasks >= 10:
            GamificationService._grant(user_id, 'task_10', achievements_dict['task_10'])
            
        # Add more logic here as needed for MVP, keep it simple for now to ensure speed
        return True
        
    @staticmethod
    def _grant(user_id, key, ach):
        AchievementModel.grant_achievement(
            user_id, key, ach['name'], ach['description'], ach['category'], ach['icon']
        )
