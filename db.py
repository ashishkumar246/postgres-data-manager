import psycopg2 #helps in connecting db to python 
import os
from dotenv import load_dotenv #load_dotenv reads values from .env

load_dotenv()#load_dotenv reads values from env.




def get_connection():
    conn = psycopg2.connect(
        host = os.getenv("DB_HOST"), #Gets the value of DB_HOST
        dbname = os.getenv("DB_NAME"),
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        port = os.getenv("DB_PORT")
    )
    return conn