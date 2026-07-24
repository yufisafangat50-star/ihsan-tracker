import datetime 
import locale 


try :
    locale .setlocale (locale .LC_TIME ,'id_ID.UTF-8')
except locale .Error :
    try :
        locale .setlocale (locale .LC_TIME ,'Indonesian_Indonesia.1252')
    except locale .Error :
        pass 

def get_today ():
    return datetime .date .today ().strftime ('%Y-%m-%d')

def get_week_range ():
    today =datetime .date .today ()
    start =today -datetime .timedelta (days =today .weekday ())
    end =start +datetime .timedelta (days =6 )
    return start .strftime ('%Y-%m-%d'),end .strftime ('%Y-%m-%d')

def get_month_range ():
    today =datetime .date .today ()
    start =today .replace (day =1 )

    if today .month ==12 :
        end =today .replace (day =31 )
    else :
        end =today .replace (month =today .month +1 ,day =1 )-datetime .timedelta (days =1 )
    return start .strftime ('%Y-%m-%d'),end .strftime ('%Y-%m-%d')

def get_week_dates ():
    today =datetime .date .today ()
    start =today -datetime .timedelta (days =today .weekday ())
    return [(start +datetime .timedelta (days =i )).strftime ('%Y-%m-%d')for i in range (7 )]

def get_last_n_days (n ):
    today =datetime .date .today ()
    return [(today -datetime .timedelta (days =i )).strftime ('%Y-%m-%d')for i in range (n -1 ,-1 ,-1 )]

def format_date_display (date_str ):
    if not date_str :
        return ""
    date_obj =datetime .datetime .strptime (date_str ,'%Y-%m-%d')
    return date_obj .strftime ('%A, %d %B %Y')

def format_date_short (date_str ):
    if not date_str :
        return ""
    date_obj =datetime .datetime .strptime (date_str ,'%Y-%m-%d')
    return date_obj .strftime ('%d %b')

def days_until (date_str ):
    if not date_str :
        return 0 
    today =datetime .date .today ()
    target =datetime .datetime .strptime (date_str ,'%Y-%m-%d').date ()
    return (target -today ).days 

def get_day_name (date_str ):
    if not date_str :
        return ""
    date_obj =datetime .datetime .strptime (date_str ,'%Y-%m-%d')
    return date_obj .strftime ('%A')

def is_today (date_str ):
    if not date_str :
        return False 
    return date_str ==get_today ()
