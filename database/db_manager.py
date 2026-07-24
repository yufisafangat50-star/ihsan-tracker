import psycopg2 
from psycopg2 .extras import RealDictCursor 
import streamlit as st 
from contextlib import contextmanager 
import os 


def get_db_url ():
    try :
        return st .secrets ["DATABASE_URL"]
    except FileNotFoundError :

        return os .environ .get ("DATABASE_URL")
    except KeyError :
        return os .environ .get ("DATABASE_URL")

@contextmanager 
def get_connection ():
    url =get_db_url ()
    if not url :
        raise ValueError ("DATABASE_URL not found in st.secrets or environment variables.")

    conn =psycopg2 .connect (url ,cursor_factory =RealDictCursor )
    try :
        yield conn 
        conn .commit ()
    except Exception as e :
        conn .rollback ()
        raise e 
    finally :
        conn .close ()

def init_database ():
    schema_path =os .path .join (os .path .dirname (__file__ ),'schema.sql')
    with open (schema_path ,'r',encoding ='utf-8')as f :
        schema_sql =f .read ()

    with get_connection ()as conn :
        with conn .cursor ()as cursor :

            cursor .execute (schema_sql )

def execute_query (query ,params =None ):
    with get_connection ()as conn :
        with conn .cursor ()as cursor :
            if params :
                cursor .execute (query ,params )
            else :
                cursor .execute (query )





            return True 

def execute_many (query ,params_list ):
    with get_connection ()as conn :
        with conn .cursor ()as cursor :
            from psycopg2 .extras import execute_batch 
            execute_batch (cursor ,query ,params_list )
            return cursor .rowcount 

def fetch_one (query ,params =None ):
    with get_connection ()as conn :
        with conn .cursor ()as cursor :
            if params :
                cursor .execute (query ,params )
            else :
                cursor .execute (query )
            row =cursor .fetchone ()
            return dict (row )if row else None 

def fetch_all (query ,params =None ):
    with get_connection ()as conn :
        with conn .cursor ()as cursor :
            if params :
                cursor .execute (query ,params )
            else :
                cursor .execute (query )
            rows =cursor .fetchall ()
            return [dict (row )for row in rows ]
