from database .db_manager import execute_query ,fetch_one ,fetch_all 

class MuhasabahModel :
    @staticmethod 
    def save_log (user_id ,log_date ,gratitude ,improvement ):
        query ='''
            INSERT INTO muhasabah_logs (user_id, log_date, gratitude, improvement)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (user_id, log_date) 
            DO UPDATE SET gratitude = EXCLUDED.gratitude, improvement = EXCLUDED.improvement, created_at = CURRENT_TIMESTAMP
        '''
        return execute_query (query ,(user_id ,log_date ,gratitude ,improvement ))

    @staticmethod 
    def get_log_by_date (user_id ,log_date ):
        query ='SELECT * FROM muhasabah_logs WHERE user_id = %s AND log_date = %s'
        return fetch_one (query ,(user_id ,log_date ))

    @staticmethod 
    def get_logs_by_user (user_id ,limit =30 ):
        query ='SELECT * FROM muhasabah_logs WHERE user_id = %s ORDER BY log_date DESC LIMIT %s'
        return fetch_all (query ,(user_id ,limit ))
