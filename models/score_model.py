from database .db_manager import execute_query ,fetch_all ,fetch_one 
import datetime 

class ProductivityScoreModel :
    @staticmethod 
    def save_score (user_id ,score ,tasks_completed ,tasks_total ,habits_completed ,habits_total ,score_date ):
        query ='''
            INSERT INTO productivity_scores (user_id, score, tasks_completed, tasks_total, habits_completed, habits_total, score_date)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT(user_id, score_date) DO UPDATE SET
                score = excluded.score,
                tasks_completed = excluded.tasks_completed,
                tasks_total = excluded.tasks_total,
                habits_completed = excluded.habits_completed,
                habits_total = excluded.habits_total,
                created_at = CURRENT_TIMESTAMP
        '''
        return execute_query (query ,(user_id ,score ,tasks_completed ,tasks_total ,habits_completed ,habits_total ,score_date ))

    @staticmethod 
    def get_score_for_date (user_id ,score_date ):
        query ='SELECT * FROM productivity_scores WHERE user_id = %s AND score_date = %s'
        return fetch_one (query ,(user_id ,score_date ))

    @staticmethod 
    def get_scores_for_range (user_id ,start_date ,end_date ):
        query ='SELECT * FROM productivity_scores WHERE user_id = %s AND score_date >= %s AND score_date <= %s ORDER BY score_date ASC'
        return fetch_all (query ,(user_id ,start_date ,end_date ))

    @staticmethod 
    def get_average_score (user_id ,days =7 ):
        today =datetime .date .today ()
        start_date =(today -datetime .timedelta (days =days -1 )).strftime ('%Y-%m-%d')

        query ='SELECT AVG(score) as avg_score FROM productivity_scores WHERE user_id = %s AND score_date >= %s'
        res =fetch_one (query ,(user_id ,start_date ))
        return res ['avg_score']if res and res ['avg_score']else 0.0 


class SpiritualScoreModel :
    @staticmethod 
    def save_score (user_id ,score ,prayer_score ,sunnah_score ,dhikr_score ,tilawah_score ,score_date ):
        query ='''
            INSERT INTO spiritual_scores (user_id, score, prayer_score, sunnah_score, dhikr_score, tilawah_score, score_date)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT(user_id, score_date) DO UPDATE SET
                score = excluded.score,
                prayer_score = excluded.prayer_score,
                sunnah_score = excluded.sunnah_score,
                dhikr_score = excluded.dhikr_score,
                tilawah_score = excluded.tilawah_score,
                created_at = CURRENT_TIMESTAMP
        '''
        return execute_query (query ,(user_id ,score ,prayer_score ,sunnah_score ,dhikr_score ,tilawah_score ,score_date ))

    @staticmethod 
    def get_score_for_date (user_id ,score_date ):
        query ='SELECT * FROM spiritual_scores WHERE user_id = %s AND score_date = %s'
        return fetch_one (query ,(user_id ,score_date ))

    @staticmethod 
    def get_scores_for_range (user_id ,start_date ,end_date ):
        query ='SELECT * FROM spiritual_scores WHERE user_id = %s AND score_date >= %s AND score_date <= %s ORDER BY score_date ASC'
        return fetch_all (query ,(user_id ,start_date ,end_date ))

    @staticmethod 
    def get_average_score (user_id ,days =7 ):
        today =datetime .date .today ()
        start_date =(today -datetime .timedelta (days =days -1 )).strftime ('%Y-%m-%d')

        query ='SELECT AVG(score) as avg_score FROM spiritual_scores WHERE user_id = %s AND score_date >= %s'
        res =fetch_one (query ,(user_id ,start_date ))
        return res ['avg_score']if res and res ['avg_score']else 0.0 
