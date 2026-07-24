import os 

BASE_DIR =os .path .dirname (os .path .dirname (os .path .abspath (__file__ )))
DB_PATH =os .path .join (BASE_DIR ,'database','ihsan_tracker.db')

APP_NAME ='Ihsan Tracker'
APP_VERSION ='1.0.0'
APP_ICON ='🌙'
SESSION_EXPIRY_DAYS =7 
BCRYPT_ROUNDS =12 
