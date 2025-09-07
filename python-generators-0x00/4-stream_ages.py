from typing import Iterator
import mysql.connector
import os

def stream_user_ages() -> Iterator[int]:
    connection = mysql.connector.connect(
        host='localhost',
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', ''),
        database='ALX_prodev',
        auth_plugin='mysql_native_password'
    )
    cursor = connection.cursor()
    cursor.execute("SELECT age FROM user_data")
    
    while True:
        row = cursor.fetchone()
        if not row:
            cursor.close()
            connection.close()
            break
        yield row[0]

def calculate_average_age() -> float:
    total = 0
    count = 0
    for age in stream_user_ages():
        total += age
        count += 1
    return total / count if count > 0 else 0

if __name__ == "__main__":
    average_age = calculate_average_age()
    print(f"Average age of users: {average_age:.2f}")
