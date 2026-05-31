from database.db_manager import execute_query, fetch_all, fetch_one
from utils.date_utils import get_today
import datetime

class HabitModel:
    @staticmethod
    def create_habit(user_id, name, description, frequency, target_per_day, icon, color):
        query = '''
            INSERT INTO habits (user_id, name, description, frequency, target_per_day, icon, color)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        '''
        return execute_query(query, (user_id, name, description, frequency, target_per_day, icon, color))

    @staticmethod
    def get_habits_by_user(user_id, active_only=True):
        query = 'SELECT * FROM habits WHERE user_id = %s'
        if active_only:
            query += ' AND is_active = true'
        query += ' ORDER BY created_at ASC'
        return fetch_all(query, (user_id,))

    @staticmethod
    def get_habit_by_id(habit_id, user_id):
        query = 'SELECT * FROM habits WHERE id = %s AND user_id = %s'
        return fetch_one(query, (habit_id, user_id))

    @staticmethod
    def update_habit(habit_id, user_id, **kwargs):
        if not kwargs:
            return False
            
        fields = []
        values = []
        for key, value in kwargs.items():
            fields.append(f"{key} = %s")
            values.append(value)
            
        values.extend([habit_id, user_id])
        query = f'UPDATE habits SET {", ".join(fields)} WHERE id = %s AND user_id = %s'
        execute_query(query, tuple(values))
        return True

    @staticmethod
    def delete_habit(habit_id, user_id):
        query = 'DELETE FROM habits WHERE id = %s AND user_id = %s'
        execute_query(query, (habit_id, user_id))
        return True

    @staticmethod
    def toggle_habit(habit_id, user_id):
        query = 'UPDATE habits SET is_active = NOT is_active WHERE id = %s AND user_id = %s'
        execute_query(query, (habit_id, user_id))
        return True

    @staticmethod
    def get_active_count(user_id):
        query = 'SELECT COUNT(*) as count FROM habits WHERE user_id = %s AND is_active = true'
        res = fetch_one(query, (user_id,))
        return res['count'] if res else 0


class HabitLogModel:
    @staticmethod
    def log_habit(habit_id, user_id, log_date, completed, value=0, notes=None):
        query = '''
            INSERT INTO habit_logs (habit_id, user_id, log_date, completed, value, notes)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT(habit_id, log_date) DO UPDATE SET
                completed = excluded.completed,
                value = excluded.value,
                notes = excluded.notes,
                created_at = CURRENT_TIMESTAMP
        '''
        return execute_query(query, (habit_id, user_id, log_date, completed, value, notes))

    @staticmethod
    def get_logs_for_date(user_id, log_date):
        query = 'SELECT * FROM habit_logs WHERE user_id = %s AND log_date = %s'
        return fetch_all(query, (user_id, log_date))

    @staticmethod
    def get_logs_for_habit(habit_id, user_id, start_date, end_date):
        query = '''
            SELECT * FROM habit_logs 
            WHERE habit_id = %s AND user_id = %s AND log_date >= %s AND log_date <= %s
            ORDER BY log_date ASC
        '''
        return fetch_all(query, (habit_id, user_id, start_date, end_date))

    @staticmethod
    def get_logs_for_date_range(user_id, start_date, end_date):
        query = '''
            SELECT * FROM habit_logs 
            WHERE user_id = %s AND log_date >= %s AND log_date <= %s
        '''
        return fetch_all(query, (user_id, start_date, end_date))

    @staticmethod
    def get_streak(habit_id, user_id):
        query = 'SELECT log_date, completed FROM habit_logs WHERE habit_id = %s AND user_id = %s ORDER BY log_date DESC'
        logs = fetch_all(query, (habit_id, user_id))
        
        if not logs:
            return 0
            
        logs_by_date = {log['log_date'].strftime('%Y-%m-%d') if isinstance(log['log_date'], datetime.date) else log['log_date']: log['completed'] for log in logs}
        
        streak = 0
        current_date = datetime.date.today()
        
        # Check today first
        today_str = current_date.strftime('%Y-%m-%d')
        if logs_by_date.get(today_str):
            streak += 1
            current_date -= datetime.timedelta(days=1)
        elif today_str in logs_by_date and not logs_by_date[today_str]:
            # Explicitly missed today
            return 0
        else:
            # Not logged today yet, start checking from yesterday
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
    def get_completion_rate(habit_id, user_id, days=30):
        today = datetime.date.today()
        start_date = (today - datetime.timedelta(days=days-1)).strftime('%Y-%m-%d')
        
        query = '''
            SELECT COUNT(*) as completed_days 
            FROM habit_logs 
            WHERE habit_id = %s AND user_id = %s AND completed = true AND log_date >= %s
        '''
        res = fetch_one(query, (habit_id, user_id, start_date))
        completed = res['completed_days'] if res else 0
        
        return (completed / days) * 100.0
