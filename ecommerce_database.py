print("E-Commerce Database Program")
import sqlite3

# Connect to database
conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

# Create customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
)
""")

# Create orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT NOT NULL,
    amount REAL NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

# Create products table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    price REAL NOT NULL
)
""")

# Create order_items table
cursor.execute("""
CREATE TABLE IF NOT EXISTS order_items (
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
""")

# Enable foreign keys
cursor.execute("PRAGMA foreign_keys = ON")

# Insert sample customers
cursor.execute("SELECT COUNT(*) FROM customers")
if cursor.fetchone()[0] == 0:
    customers = [
        (1, "Rahul", "Mumbai"),
        (2, "Priya", "Surat"),
        (3, "Amit", "Ahmedabad"),
        (4, "Neha", "Mumbai"),
        (5, "Karan", "Delhi"),
        (6, "Pooja", "Surat")
    ]

    cursor.executemany(
        "INSERT INTO customers VALUES (?, ?, ?)", customers
    )

# Insert sample products
cursor.execute("SELECT COUNT(*) FROM products")
if cursor.fetchone()[0] == 0:
    products = [
        (1, "Laptop", 55000),
        (2, "Mobile", 25000),
        (3, "Headphones", 3000),
        (4, "Keyboard", 2000),
        (5, "Monitor", 12000)
    ]

    cursor.executemany(
        "INSERT INTO products VALUES (?, ?, ?)", products
    )

# Insert sample orders
cursor.execute("SELECT COUNT(*) FROM orders")
if cursor.fetchone()[0] == 0:
    orders = [
        (101, 1, "2026-01-10", 60000),
        (102, 2, "2026-01-15", 30000),
        (103, 1, "2026-02-05", 25000),
        (104, 3, "2026-02-12", 55000),
        (105, 4, "2026-03-08", 15000),
        (106, 2, "2026-03-20", 25000),
        (107, 5, "2026-03-25", 70000)
    ]

    cursor.executemany(
        "INSERT INTO orders VALUES (?, ?, ?, ?)", orders
    )

# Insert sample order items
cursor.execute("SELECT COUNT(*) FROM order_items")
if cursor.fetchone()[0] == 0:
    order_items = [
        (101, 1, 1),
        (101, 3, 2),
        (102, 2, 1),
        (103, 2, 1),
        (104, 1, 1),
        (105, 4, 2),
        (106, 5, 1),
        (107, 1, 1)
    ]

    cursor.executemany(
        "INSERT INTO order_items VALUES (?, ?, ?)", order_items
    )

conn.commit()


# 1. Total orders per customer
print("\n1. Total Orders Per Customer")

cursor.execute("""
SELECT customers.name, COUNT(orders.order_id)
FROM customers
LEFT JOIN orders
ON customers.customer_id = orders.customer_id
GROUP BY customers.customer_id, customers.name
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1], "orders")


# 2. Customers who never placed an order
print("\n2. Customers Who Never Placed an Order")

cursor.execute("""
SELECT name, city
FROM customers
WHERE customer_id NOT IN (
    SELECT customer_id FROM orders
)
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1])


# 3. Highest selling product
print("\n3. Highest Selling Product")

cursor.execute("""
SELECT products.product_name,
       SUM(order_items.quantity) AS total_sold
FROM products
INNER JOIN order_items
ON products.product_id = order_items.product_id
GROUP BY products.product_id, products.product_name
ORDER BY total_sold DESC
LIMIT 1
""")

result = cursor.fetchone()

if result:
    print(result[0], "-", result[1], "units sold")


# 4. Monthly sales report
print("\n4. Monthly Sales Report")

cursor.execute("""
SELECT strftime('%Y-%m', order_date) AS month,
       SUM(amount) AS total_sales
FROM orders
GROUP BY strftime('%Y-%m', order_date)
ORDER BY month
""")

for row in cursor.fetchall():
    print(row[0], "-", "₹", row[1])


# 5. Customers with total purchase > ₹50,000
print("\n5. Customers With Total Purchase Above ₹50,000")

cursor.execute("""
SELECT customers.name, SUM(orders.amount) AS total_purchase
FROM customers
INNER JOIN orders
ON customers.customer_id = orders.customer_id
GROUP BY customers.customer_id, customers.name
HAVING SUM(orders.amount) > 50000
""")

for row in cursor.fetchall():
    print(row[0], "-", "₹", row[1])


# 6. Top 3 cities by revenue
print("\n6. Top 3 Cities By Revenue")

cursor.execute("""
SELECT customers.city, SUM(orders.amount) AS revenue
FROM customers
INNER JOIN orders
ON customers.customer_id = orders.customer_id
GROUP BY customers.city
ORDER BY revenue DESC
LIMIT 3
""")

for row in cursor.fetchall():
    print(row[0], "-", "₹", row[1])


# Close database connection
conn.close()

print("\nAll E-Commerce Database Tasks Completed Successfully!")
