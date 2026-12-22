print("Database Optimization Program")
import sqlite3
import time

# Connect to existing E-Commerce database
conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

# 1. Add index to improve search on orders.customer_id
print("\n1. Creating Index on orders.customer_id")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_orders_customer_id
ON orders(customer_id)
""")

conn.commit()

print("Index created successfully!")


# 2. Use EXPLAIN to analyze query
print("\n2. EXPLAIN QUERY PLAN")

query = """
SELECT *
FROM orders
WHERE customer_id = 1
"""

cursor.execute("EXPLAIN QUERY PLAN " + query)

for row in cursor.fetchall():
    print(row)


# 3. Optimize a slow JOIN query
print("\n3. Optimized JOIN Query")

# Before optimization
slow_query = """
SELECT customers.name, orders.order_id, orders.amount
FROM customers
JOIN orders
ON customers.customer_id = orders.customer_id
WHERE orders.customer_id = 1
"""

# After optimization
optimized_query = """
SELECT customers.name, orders.order_id, orders.amount
FROM orders
INNER JOIN customers
ON orders.customer_id = customers.customer_id
WHERE orders.customer_id = ?
"""

# Execute optimized query
cursor.execute(optimized_query, (1,))

for row in cursor.fetchall():
    print(
        "Customer:", row[0],
        "| Order ID:", row[1],
        "| Amount:", row[2]
    )

# Compare execution time
print("\nQuery Execution Time Comparison")

start = time.perf_counter()
for i in range(1000):
    cursor.execute(slow_query)
    cursor.fetchall()
slow_time = time.perf_counter() - start

start = time.perf_counter()
for i in range(1000):
    cursor.execute(optimized_query, (1,))
    cursor.fetchall()
optimized_time = time.perf_counter() - start

print("Original query time:", round(slow_time, 6), "seconds")
print("Optimized query time:", round(optimized_time, 6), "seconds")


# Analyze optimized query
print("\nEXPLAIN for Optimized JOIN Query")

cursor.execute("EXPLAIN QUERY PLAN " + optimized_query, (1,))

for row in cursor.fetchall():
    print(row)


# 4. Explain when index should not be used
print("\n4. When Index Should Not Be Used")

reasons = [
    "1. Small tables with very few records.",
    "2. Columns with very few distinct values.",
    "3. Tables with frequent INSERT, UPDATE and DELETE operations.",
    "4. Columns that are rarely searched.",
    "5. Indexes that consume unnecessary storage space."
]

for reason in reasons:
    print(reason)


# Close connection
conn.close()

print("\nAll Database Optimization Tasks Completed Successfully!")
