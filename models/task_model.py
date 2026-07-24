from database .db_manager import execute_query ,fetch_all ,fetch_one 

class TaskModel :
    @staticmethod 
    def create_task (user_id ,title ,description ,priority ,category ,deadline ):
        query ='''
            INSERT INTO tasks (user_id, title, description, priority, category, deadline)
            VALUES (%s, %s, %s, %s, %s, %s)
        '''
        return execute_query (query ,(user_id ,title ,description ,priority ,category ,deadline ))

    @staticmethod 
    def get_tasks_by_user (user_id ,status =None ,category =None ,priority =None ):
        query ='SELECT * FROM tasks WHERE user_id = %s'
        params =[user_id ]

        if status :
            query +=' AND status = %s'
            params .append (status )
        if category :
            query +=' AND category = %s'
            params .append (category )
        if priority :
            query +=' AND priority = %s'
            params .append (priority )

        query +=' ORDER BY deadline ASC NULLS LAST, created_at DESC'
        return fetch_all (query ,tuple (params ))

    @staticmethod 
    def get_task_by_id (task_id ,user_id ):
        query ='SELECT * FROM tasks WHERE id = %s AND user_id = %s'
        return fetch_one (query ,(task_id ,user_id ))

    @staticmethod 
    def update_task (task_id ,user_id ,**kwargs ):
        if not kwargs :
            return False 

        fields =[]
        values =[]
        for key ,value in kwargs .items ():
            fields .append (f"{key } = %s")
            values .append (value )

        values .extend ([task_id ,user_id ])
        query =f'UPDATE tasks SET {", ".join (fields )} WHERE id = %s AND user_id = %s'
        execute_query (query ,tuple (values ))
        return True 

    @staticmethod 
    def delete_task (task_id ,user_id ):
        query ='DELETE FROM tasks WHERE id = %s AND user_id = %s'
        execute_query (query ,(task_id ,user_id ))
        return True 

    @staticmethod 
    def complete_task (task_id ,user_id ):
        query ='''
            UPDATE tasks 
            SET status = 'completed', completed_at = CURRENT_TIMESTAMP 
            WHERE id = %s AND user_id = %s
        '''
        execute_query (query ,(task_id ,user_id ))
        return True 

    @staticmethod 
    def get_tasks_for_date (user_id ,date_str ):
        query ='''
            SELECT * FROM tasks 
            WHERE user_id = %s 
            AND (
                (status IN ('pending', 'in_progress') AND DATE(created_at) <= %s)
                OR 
                (status = 'completed' AND DATE(completed_at) = %s)
            )
            ORDER BY priority DESC
        '''
        return fetch_all (query ,(user_id ,date_str ,date_str ))

    @staticmethod 
    def get_completed_count (user_id ):
        query ="SELECT COUNT(*) as count FROM tasks WHERE user_id = %s AND status = 'completed'"
        res =fetch_one (query ,(user_id ,))
        return res ['count']if res else 0 

    @staticmethod 
    def get_completed_urgent_on_time (user_id ):
        query ='''
            SELECT COUNT(*) as count FROM tasks 
            WHERE user_id = %s 
            AND status = 'completed' 
            AND priority = 'urgent' 
            AND (deadline IS NULL OR DATE(completed_at) <= deadline)
        '''
        res =fetch_one (query ,(user_id ,))
        return res ['count']if res else 0 

    @staticmethod 
    def get_tasks_by_date_range (user_id ,start_date ,end_date ):
        query ='''
            SELECT * FROM tasks 
            WHERE user_id = %s 
            AND (
                (status = 'completed' AND DATE(completed_at) >= %s AND DATE(completed_at) <= %s)
                OR (status IN ('pending', 'in_progress') AND deadline >= %s AND deadline <= %s)
            )
        '''
        return fetch_all (query ,(user_id ,start_date ,end_date ,start_date ,end_date ))
