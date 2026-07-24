from database .db_manager import execute_query ,fetch_all ,fetch_one 

class AchievementModel :
    @staticmethod 
    def grant_achievement (user_id ,achievement_key ,achievement_name ,description ,category ,icon ):
        query ='''
            INSERT INTO achievements (user_id, achievement_key, achievement_name, description, category, icon)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (user_id, achievement_key) DO NOTHING
        '''
        execute_query (query ,(user_id ,achievement_key ,achievement_name ,description ,category ,icon ))
        return True 

    @staticmethod 
    def get_user_achievements (user_id ):
        query ='SELECT * FROM achievements WHERE user_id = %s ORDER BY earned_at DESC'
        return fetch_all (query ,(user_id ,))

    @staticmethod 
    def has_achievement (user_id ,achievement_key ):
        query ='SELECT 1 FROM achievements WHERE user_id = %s AND achievement_key = %s'
        return fetch_one (query ,(user_id ,achievement_key ))is not None 

    @staticmethod 
    def get_achievement_count (user_id ):
        query ='SELECT COUNT(*) as count FROM achievements WHERE user_id = %s'
        res =fetch_one (query ,(user_id ,))
        return res ['count']if res else 0 

    @staticmethod 
    def get_recent_achievements (user_id ,limit =5 ):
        query ='SELECT * FROM achievements WHERE user_id = %s ORDER BY earned_at DESC LIMIT %s'
        return fetch_all (query ,(user_id ,limit ))
