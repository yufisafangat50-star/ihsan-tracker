from database.db_manager import execute_query, fetch_all, fetch_one

class TilawahModel:
    @staticmethod
    def log_tilawah(user_id, surah_name, page_count, ayah_count, duration_minutes, log_date, notes=None):
        query = '''
            INSERT INTO tilawah_logs (user_id, surah_name, page_count, ayah_count, duration_minutes, log_date, notes)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        '''
        return execute_query(query, (user_id, surah_name, page_count, ayah_count, duration_minutes, log_date, notes))

    @staticmethod
    def get_tilawah_for_date(user_id, log_date):
        query = 'SELECT * FROM tilawah_logs WHERE user_id = %s AND log_date = %s'
        return fetch_all(query, (user_id, log_date))

    @staticmethod
    def get_tilawah_for_date_range(user_id, start_date, end_date):
        query = 'SELECT * FROM tilawah_logs WHERE user_id = %s AND log_date >= %s AND log_date <= %s'
        return fetch_all(query, (user_id, start_date, end_date))

    @staticmethod
    def get_total_pages(user_id):
        query = 'SELECT SUM(page_count) as total FROM tilawah_logs WHERE user_id = %s'
        res = fetch_one(query, (user_id,))
        return res['total'] if res and res['total'] else 0.0

    @staticmethod
    def get_tilawah_summary(user_id, days=30):
        import datetime
        today = datetime.date.today()
        start_date = (today - datetime.timedelta(days=days-1)).strftime('%Y-%m-%d')
        
        query = '''
            SELECT 
                SUM(page_count) as total_pages,
                SUM(ayah_count) as total_ayah,
                SUM(duration_minutes) as total_duration,
                COUNT(DISTINCT log_date) as days_count
            FROM tilawah_logs 
            WHERE user_id = %s AND log_date >= %s
        '''
        res = fetch_one(query, (user_id, start_date))
        
        return {
            'total_pages': res['total_pages'] if res['total_pages'] else 0.0,
            'total_ayah': res['total_ayah'] if res['total_ayah'] else 0,
            'total_duration': res['total_duration'] if res['total_duration'] else 0,
            'days_count': res['days_count'] if res['days_count'] else 0
        }
