
import sqlite3
import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
conn = sqlite3.connect(os.path.join(BASE_DIR, "smartcart.db"))

print("PRODUCTS:")
print(pd.read_sql_query(
    "SELECT product_id, name, category FROM products", conn
))

print("\nPURCHASES:")
print(pd.read_sql_query(
    "SELECT * FROM purchases", conn
))

conn.close()
