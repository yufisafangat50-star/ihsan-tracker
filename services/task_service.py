from models .task_model import TaskModel 
from services .scoring_service import ScoringService 

class TaskService :
    @staticmethod 
    def get_user_tasks (user_id ,status =None ,category =None ,priority =None ):
        return TaskModel .get_tasks_by_user (user_id ,status ,category ,priority )

    @staticmethod 
    def create_task (user_id ,title ,description ,priority ,category ,deadline ):
        from utils .validators import validate_task_title 
        v_title ,e_title =validate_task_title (title )
        if not v_title :
            return False ,e_title 

        task_id =TaskModel .create_task (user_id ,title ,description ,priority ,category ,deadline )
        return True ,"Task berhasil ditambahkan"

    @staticmethod 
    def complete_task (task_id ,user_id ,date_str =None ):
        TaskModel .complete_task (task_id ,user_id )
        if date_str :
            ScoringService .update_productivity_score (user_id ,date_str )


        from models .user_model import UserModel 
        UserModel .add_xp (user_id ,10 )
        return True 

    @staticmethod 
    def delete_task (task_id ,user_id ,date_str =None ):
        TaskModel .delete_task (task_id ,user_id )
        if date_str :
            ScoringService .update_productivity_score (user_id ,date_str )
        return True 
