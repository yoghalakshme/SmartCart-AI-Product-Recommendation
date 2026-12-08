
import sqlite3
import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "smartcart.db")

conn = sqlite3.connect(DB_PATH)

query = """
SELECT
    pu.purchase_id,
    pu.user_id,
    pu.product_id,
    p.name,
    p.category
FROM purchases AS pu
INNER JOIN products AS p
ON pu.product_id = p.product_id
"""

result = pd.read_sql_query(query, conn)

print("JOIN RESULT:")
print(result.to_string(index=False))

conn.close()
