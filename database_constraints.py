print("Database Constraints Program")
import sqlite3

# Connect to database
conn = sqlite3.connect("user_orders.db")
cursor = conn.cursor()

# Enable foreign key support
cursor.execute("PRAGMA foreign_keys = ON")

# 1. Create users table with Primary Key, Unique Email and Not Null Password
print("\n1. Creating Users Table")

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_name TEXT NOT NULL,
    email TEXT UNIQUE,
    password TEXT NOT NULL
)
""")

print("Users table created successfully!")

# 2. Create orders table with Foreign Key between orders and users
print("\n2. Creating Orders Table with Foreign Key")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    product_name TEXT NOT NULL,
    amount REAL NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
)
""")

print("Orders table created with foreign key!")

# Insert sample data only if tables are empty
cursor.execute("SELECT COUNT(*) FROM users")
if cursor.fetchone()[0] == 0:
    users = [
        ("Rahul", "rahul@gmail.com", "pass123"),
        ("Priya", "priya@gmail.com", "pass456"),
        ("Amit", "amit@gmail.com", "pass789")
    ]

    cursor.executemany("""
    INSERT INTO users (user_name, email, password)
    VALUES (?, ?, ?)
    """, users)

cursor.execute("SELECT COUNT(*) FROM orders")
if cursor.fetchone()[0] == 0:
    orders = [
        (1, "Laptop", 55000),
        (1, "Mouse", 1000),
        (2, "Keyboard", 2000),
        (3, "Monitor", 12000),
        (2, "Headphones", 3000)
    ]

    cursor.executemany("""
    INSERT INTO orders (user_id, product_name, amount)
    VALUES (?, ?, ?)
    """, orders)

conn.commit()

# 3. Create index on email column
print("\n3. Creating Index on Email Column")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_users_email
ON users(email)
""")

print("Email index created successfully!")

# 4. Create view to display user order summary
print("\n4. Creating User Order Summary View")

cursor.execute("DROP VIEW IF EXISTS user_order_summary")

cursor.execute("""
CREATE VIEW user_order_summary AS
SELECT
    users.user_id,
    users.user_name,
    users.email,
    COUNT(orders.order_id) AS total_orders,
    COALESCE(SUM(orders.amount), 0) AS total_amount
FROM users
LEFT JOIN orders
ON users.user_id = orders.user_id
GROUP BY users.user_id, users.user_name, users.email
""")

print("User order summary view created successfully!")

# 5. Display User Order Summary
print("\n5. User Order Summary")

cursor.execute("""
SELECT user_name, email, total_orders, total_amount
FROM user_order_summary
""")

for row in cursor.fetchall():
    print("\nName:", row[0])
    print("Email:", row[1])
    print("Total Orders:", row[2])
    print("Total Amount:", row[3])

# Close connection
conn.close()

print("\nAll database operations completed successfully!")
