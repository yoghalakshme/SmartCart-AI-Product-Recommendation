
import sqlite3

# Connect to database
conn = sqlite3.connect("smartcart.db")
cursor = conn.cursor()

# Create Users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL
)
""")

# Create Products table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT,
    description TEXT,
    price REAL
)
""")

# Create Purchases table
cursor.execute("""
CREATE TABLE IF NOT EXISTS purchases (
    purchase_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    product_id INTEGER,
    purchase_date TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(user_id),
    FOREIGN KEY(product_id) REFERENCES products(product_id)
)
""")

# Add purchase_date to existing database if missing
cursor.execute("PRAGMA table_info(purchases)")
columns = [column[1] for column in cursor.fetchall()]

if "purchase_date" not in columns:
    cursor.execute("""
    ALTER TABLE purchases
    ADD COLUMN purchase_date TEXT
    """)

# Update old purchase records
cursor.execute("""
UPDATE purchases
SET purchase_date = CURRENT_TIMESTAMP
WHERE purchase_date IS NULL
""")

# Insert sample users
cursor.execute("SELECT COUNT(*) FROM users")

if cursor.fetchone()[0] == 0:
    cursor.executemany(
        "INSERT INTO users (username) VALUES (?)",
        [("Arun",), ("Priya",), ("Kumar",)]
    )
    # Add test user with no purchase history
cursor.execute("""
INSERT OR IGNORE INTO users (user_id, username)
VALUES (4, 'TestUser')
""")
# Insert sample products
cursor.execute("SELECT COUNT(*) FROM products")

if cursor.fetchone()[0] == 0:

    products = [
        ("Laptop", "Electronics", "Gaming laptop 16GB RAM", 55000),
        ("Mouse", "Electronics", "Wireless computer mouse", 700),
        ("Keyboard", "Electronics", "Mechanical gaming keyboard", 1500),
        ("Headphones", "Electronics", "Bluetooth wireless headphones", 2000),
        ("Smartphone", "Electronics", "Android mobile phone", 25000),
        ("T-Shirt", "Fashion", "Cotton casual T-shirt", 500),
        ("Jeans", "Fashion", "Denim blue jeans", 1200),
        ("Shoes", "Fashion", "Running sports shoes", 1800),
        ("Laptop Stand", "Accessories", "Adjustable laptop stand", 900),
        ("USB Hub", "Accessories", "Multiport USB adapter", 600)
    ]

    cursor.executemany("""
    INSERT INTO products (name, category, description, price)
    VALUES (?, ?, ?, ?)
    """, products)

# Insert sample purchase history
cursor.execute("SELECT COUNT(*) FROM purchases")

if cursor.fetchone()[0] == 0:

    purchases = [
        (1, 1),  # Arun - Laptop
        (1, 2),  # Arun - Mouse
        (2, 6),  # Priya - T-Shirt
        (2, 7),  # Priya - Jeans
        (3, 3),  # Kumar - Keyboard
        (3, 4)   # Kumar - Headphones
    ]

    cursor.executemany("""
    INSERT INTO purchases (user_id, product_id)
    VALUES (?, ?)
    """, purchases)

conn.commit()

# Display products
cursor.execute("SELECT * FROM products")
rows = cursor.fetchall()

print("DATABASE CREATED SUCCESSFULLY")
print("\nPRODUCT DETAILS")

for row in rows:
    print(row)

# Display purchase history
cursor.execute("""
SELECT u.username, p.name, pu.purchase_date
FROM purchases pu
JOIN users u ON pu.user_id = u.user_id
JOIN products p ON pu.product_id = p.product_id
""")

print("\nPURCHASE HISTORY")

for row in cursor.fetchall():
    print(row)

# Display users
print("\nUSER DETAILS")

cursor.execute("SELECT * FROM users")

for row in cursor.fetchall():
    print(row)

# Display purchase details
print("\nPURCHASE DETAILS")

cursor.execute("SELECT * FROM purchases")

for row in cursor.fetchall():
    print(row)

conn.close()

print("\nDATABASE UPDATED SUCCESSFULLY!")
