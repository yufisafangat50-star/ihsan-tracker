import bcrypt
from models.user_model import UserModel

class AuthService:
    @staticmethod
    def register(username, email, password, full_name):
        from utils.validators import validate_username, validate_email, validate_password
        
        v_user, e_user = validate_username(username)
        if not v_user: return False, e_user
        
        v_email, e_email = validate_email(email)
        if not v_email: return False, e_email
        
        v_pass, e_pass = validate_password(password)
        if not v_pass: return False, e_pass
        
        if UserModel.username_exists(username):
            return False, "Username sudah digunakan"
            
        if UserModel.email_exists(email):
            return False, "Email sudah digunakan"
            
        salt = bcrypt.gensalt(12)
        password_hash = bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
        
        user_id = UserModel.create_user(username, email, password_hash, full_name)
        return True, "Registrasi berhasil"

    @staticmethod
    def login(username, password):
        user = UserModel.get_user_by_username(username)
        if not user:
            return False, "Username atau password salah", None
            
        if bcrypt.checkpw(password.encode('utf-8'), user['password_hash'].encode('utf-8')):
            UserModel.update_last_login(user['id'])
            return True, "Login berhasil", user
            
        return False, "Username atau password salah", None
