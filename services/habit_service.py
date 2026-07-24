from models .habit_model import HabitModel ,HabitLogModel 
from services .scoring_service import ScoringService 

class HabitService :
    @staticmethod 
    def get_user_habits (user_id ,active_only =True ):
        return HabitModel .get_habits_by_user (user_id ,active_only )

    @staticmethod 
    def create_habit (user_id ,name ,description ,frequency ,target_per_day ,icon ,color ):
        from utils .validators import validate_habit_name 
        v_name ,e_name =validate_habit_name (name )
        if not v_name :
            return False ,e_name 

        HabitModel .create_habit (user_id ,name ,description ,frequency ,target_per_day ,icon ,color )
        return True ,"Habit berhasil ditambahkan"

    @staticmethod 
    def toggle_habit_status (habit_id ,user_id ):
        return HabitModel .toggle_habit (habit_id ,user_id )

    @staticmethod 
    def log_habit (habit_id ,user_id ,date_str ,completed ,value =0 ,notes =None ):
        HabitLogModel .log_habit (habit_id ,user_id ,date_str ,completed ,value ,notes )
        ScoringService .update_productivity_score (user_id ,date_str )

        if completed :
            from models .user_model import UserModel 
            UserModel .add_xp (user_id ,5 )

        return True 
