import re 

def validate_username (username ):
    if not username :
        return False ,"Username tidak boleh kosong"
    if not re .match (r"^[a-zA-Z0-9_]{3,20}$",username ):
        return False ,"Username harus 3-20 karakter dan hanya boleh berisi huruf, angka, atau underscore"
    return True ,""

def validate_email (email ):
    if not email :
        return False ,"Email tidak boleh kosong"
    if not re .match (r"^[^@]+@[^@]+\.[^@]+$",email ):
        return False ,"Format email tidak valid"
    return True ,""

def validate_password (password ):
    if not password :
        return False ,"Password tidak boleh kosong"
    if len (password )<8 :
        return False ,"Password minimal 8 karakter"
    if not any (char .isupper ()for char in password ):
        return False ,"Password harus memiliki setidaknya 1 huruf besar"
    if not any (char .isdigit ()for char in password ):
        return False ,"Password harus memiliki setidaknya 1 angka"
    return True ,""

def validate_password_match (password ,confirm ):
    if password !=confirm :
        return False ,"Password tidak cocok"
    return True ,""

def validate_task_title (title ):
    if not title or not title .strip ():
        return False ,"Judul task tidak boleh kosong"
    if len (title )>200 :
        return False ,"Judul task maksimal 200 karakter"
    return True ,""

def validate_habit_name (name ):
    if not name or not name .strip ():
        return False ,"Nama habit tidak boleh kosong"
    if len (name )>100 :
        return False ,"Nama habit maksimal 100 karakter"
    return True ,""
