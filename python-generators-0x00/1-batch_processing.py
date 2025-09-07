from typing import List, Dict, Any, Iterator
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

def stream_users_in_batches(batch_size: int) -> Iterator[List[Dict[str, Any]]]:
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM user_data")
    
    while True:
        batch = cursor.fetchmany(batch_size)
        if not batch:
            cursor.close()
            connection.close()
            break
        yield batch

def batch_processing(batch_size: int) -> None:
    for batch in stream_users_in_batches(batch_size):
        for user in filter(lambda x: x['age'] > 25, batch):
            print(user)
