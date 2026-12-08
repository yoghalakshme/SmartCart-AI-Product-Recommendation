
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "smartcart.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

for user_id in [1, 2, 3]:

    print("\nUser ID:", user_id)

    cursor.execute(
        "SELECT * FROM purchases WHERE user_id = ?",
        (user_id,)
    )

    print(cursor.fetchall())

conn.close()
