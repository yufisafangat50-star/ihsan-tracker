from database.db_manager import execute_query, fetch_all, fetch_one
import datetime

class PrayerModel:
    @staticmethod
    def log_prayer(user_id, prayer_name, prayer_type, status, log_date):
        query = '''
            INSERT INTO prayer_logs (user_id, prayer_name, prayer_type, status, log_date)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT(user_id, prayer_name, log_date) DO UPDATE SET
                status = excluded.status,
                prayer_type = excluded.prayer_type,
                created_at = CURRENT_TIMESTAMP
        '''
        return execute_query(query, (user_id, prayer_name, prayer_type, status, log_date))

    @staticmethod
    def get_prayers_for_date(user_id, log_date):
        query = 'SELECT * FROM prayer_logs WHERE user_id = %s AND log_date = %s'
        return fetch_all(query, (user_id, log_date))

    @staticmethod
    def get_prayers_for_date_range(user_id, start_date, end_date):
        query = 'SELECT * FROM prayer_logs WHERE user_id = %s AND log_date >= %s AND log_date <= %s'
        return fetch_all(query, (user_id, start_date, end_date))

    @staticmethod
    def get_wajib_for_date(user_id, log_date):
        query = "SELECT * FROM prayer_logs WHERE user_id = %s AND log_date = %s AND prayer_type = 'wajib'"
        return fetch_all(query, (user_id, log_date))

    @staticmethod
    def get_sunnah_for_date(user_id, log_date):
        query = "SELECT * FROM prayer_logs WHERE user_id = %s AND log_date = %s AND prayer_type = 'sunnah'"
        return fetch_all(query, (user_id, log_date))

    @staticmethod
    def get_prayer_streak(user_id):
        # A day is a streak if all 5 wajib prayers are NOT missed
        query = '''
            SELECT log_date, COUNT(*) as cnt, SUM(CASE WHEN status != 'missed' THEN 1 ELSE 0 END) as valid_cnt
            FROM prayer_logs
            WHERE user_id = %s AND prayer_type = 'wajib'
            GROUP BY log_date
            ORDER BY log_date DESC
        '''
        logs = fetch_all(query, (user_id,))
        
        if not logs:
            return 0
            
        valid_dates = {log['log_date'].strftime('%Y-%m-%d') if isinstance(log['log_date'], datetime.date) else log['log_date']: (log['valid_cnt'] == 5) for log in logs}
        
        streak = 0
        current_date = datetime.date.today()
        
        today_str = current_date.strftime('%Y-%m-%d')
        if valid_dates.get(today_str):
            streak += 1
            current_date -= datetime.timedelta(days=1)
        elif today_str in valid_dates and not valid_dates[today_str]:
            return 0
        else:
            current_date -= datetime.timedelta(days=1)
            
        while True:
            date_str = current_date.strftime('%Y-%m-%d')
            if valid_dates.get(date_str):
                streak += 1
                current_date -= datetime.timedelta(days=1)
            else:
                break
                
        return streak

    @staticmethod
    def get_sunnah_streak(user_id, prayer_name):
        query = '''
            SELECT log_date, status FROM prayer_logs 
            WHERE user_id = %s AND prayer_name = %s AND prayer_type = 'sunnah'
            ORDER BY log_date DESC
        '''
        logs = fetch_all(query, (user_id, prayer_name))
        
        if not logs:
            return 0
            
        logs_by_date = {log['log_date'].strftime('%Y-%m-%d') if isinstance(log['log_date'], datetime.date) else log['log_date']: (log['status'] != 'missed') for log in logs}
        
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
