from database.db_manager import execute_query, fetch_all, fetch_one
import datetime

class DhikrModel:
    @staticmethod
    def log_dhikr(user_id, dhikr_type, is_completed, log_date):
        query = '''
            INSERT INTO dhikr_logs (user_id, dhikr_type, is_completed, log_date)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT(user_id, dhikr_type, log_date) DO UPDATE SET
                is_completed = excluded.is_completed,
                created_at = CURRENT_TIMESTAMP
        '''
        return execute_query(query, (user_id, dhikr_type, is_completed, log_date))

    @staticmethod
    def get_dhikr_for_date(user_id, log_date):
        query = 'SELECT * FROM dhikr_logs WHERE user_id = %s AND log_date = %s'
        return fetch_all(query, (user_id, log_date))

    @staticmethod
    def get_dhikr_for_date_range(user_id, start_date, end_date):
        query = 'SELECT * FROM dhikr_logs WHERE user_id = %s AND log_date >= %s AND log_date <= %s'
        return fetch_all(query, (user_id, start_date, end_date))

    @staticmethod
    def get_dhikr_streak(user_id, dhikr_type):
        query = '''
            SELECT log_date, is_completed FROM dhikr_logs 
            WHERE user_id = %s AND dhikr_type = %s 
            ORDER BY log_date DESC
        '''
        logs = fetch_all(query, (user_id, dhikr_type))
        
        if not logs:
            return 0
            
        logs_by_date = {log['log_date'].strftime('%Y-%m-%d') if isinstance(log['log_date'], datetime.date) else log['log_date']: log['is_completed'] for log in logs}
        
        streak = 0
        current_date = datetime.date.today()
        
        today_str = current_date.strftime('%Y-%m-%d')
        if logs_by_date.get(today_str):
            streak += 1
            current_date -= datetime.timedelta(days=1)
        elif today_str in logs_by_date and not logs_by_date[today_str]:
            return 0
        else:
            current_date -= datetime.timedelta(days=1)
            
        while True:
            date_str = current_date.strftime('%Y-%m-%d')
            if logs_by_date.get(date_str):
                streak += 1
                current_date -= datetime.timedelta(days=1)
            else:
                break
                
        return streak

    @staticmethod
    def get_dhikr_consistency(user_id, days=30):
        today = datetime.date.today()
        start_date = (today - datetime.timedelta(days=days-1)).strftime('%Y-%m-%d')
        
        query = '''
            SELECT COUNT(*) as completed_count 
            FROM dhikr_logs 
            WHERE user_id = %s AND is_completed = true AND log_date >= %s
        '''
        res = fetch_one(query, (user_id, start_date))
        completed = res['completed_count'] if res else 0
        
        # Total possible = 2 (pagi & petang) * days
        return (completed / (days * 2)) * 100.0
