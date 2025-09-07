import mysql.connector
import os

def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', ''),
        database='ALX_prodev',
        auth_plugin='mysql_native_password'
    )

def stream_users():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM user_data")
    
    while True:
        row = cursor.fetchone()
        if not row:
            cursor.close()
            connection.close()
            break
        yield row
