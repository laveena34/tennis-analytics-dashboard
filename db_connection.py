import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password=os.getenv("DB_PASSWORD"),
            database="tennis_analytics"
        )
        return connection
    except mysql.connector.Error as err:
        print("Database Connection Error:", err)
        return None