from database .db_manager import execute_query ,fetch_all ,fetch_one 

class SettingsModel :
    @staticmethod 
    def set_setting (user_id ,setting_key ,setting_value ):
        query ='''
            INSERT INTO user_settings (user_id, setting_key, setting_value)
            VALUES (%s, %s, %s)
            ON CONFLICT(user_id, setting_key) DO UPDATE SET
                setting_value = excluded.setting_value,
                updated_at = CURRENT_TIMESTAMP
        '''
        return execute_query (query ,(user_id ,setting_key ,setting_value ))

    @staticmethod 
    def get_setting (user_id ,setting_key ,default =None ):
        query ='SELECT setting_value FROM user_settings WHERE user_id = %s AND setting_key = %s'
        res =fetch_one (query ,(user_id ,setting_key ))
        return res ['setting_value']if res else default 

    @staticmethod 
    def get_all_settings (user_id ):
        query ='SELECT setting_key, setting_value FROM user_settings WHERE user_id = %s'
        rows =fetch_all (query ,(user_id ,))
        return {row ['setting_key']:row ['setting_value']for row in rows }

    @staticmethod 
    def delete_setting (user_id ,setting_key ):
        query ='DELETE FROM user_settings WHERE user_id = %s AND setting_key = %s'
        execute_query (query ,(user_id ,setting_key ))
        return True 
