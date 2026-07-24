from database .db_manager import execute_query ,fetch_one 

class UserModel :
    @staticmethod 
    def create_user (username ,email ,password_hash ,full_name ):
        query ='''
            INSERT INTO users (username, email, password_hash, full_name)
            VALUES (%s, %s, %s, %s)
        '''
        return execute_query (query ,(username ,email ,password_hash ,full_name ))

    @staticmethod 
    def get_user_by_username (username ):
        query ='SELECT * FROM users WHERE username = %s'
        return fetch_one (query ,(username ,))

    @staticmethod 
    def get_user_by_email (email ):
        query ='SELECT * FROM users WHERE email = %s'
        return fetch_one (query ,(email ,))

    @staticmethod 
    def get_user_by_id (user_id ):
        query ='SELECT * FROM users WHERE id = %s'
        return fetch_one (query ,(user_id ,))

    @staticmethod 
    def update_last_login (user_id ):
        query ='UPDATE users SET last_login = CURRENT_TIMESTAMP WHERE id = %s'
        execute_query (query ,(user_id ,))

    @staticmethod 
    def update_user (user_id ,**kwargs ):
        if not kwargs :
            return False 

        fields =[]
        values =[]
        for key ,value in kwargs .items ():
            fields .append (f"{key } = %s")
            values .append (value )

        values .append (user_id )
        query =f'UPDATE users SET {", ".join (fields )} WHERE id = %s'
        execute_query (query ,tuple (values ))
        return True 

    @staticmethod 
    def username_exists (username ):
        query ='SELECT 1 FROM users WHERE username = %s'
        return fetch_one (query ,(username ,))is not None 

    @staticmethod 
    def email_exists (email ):
        query ='SELECT 1 FROM users WHERE email = %s'
        return fetch_one (query ,(email ,))is not None 

    @staticmethod 
    def add_xp (user_id ,xp_amount ):
        query ='UPDATE users SET xp = COALESCE(xp, 0) + %s WHERE id = %s'
        execute_query (query ,(xp_amount ,user_id ))
        return True 
