print("Advanced SQL Queries Program")
import sqlite3
from datetime import date, timedelta

# Connect to database
conn = sqlite3.connect("advanced_sql.db")
cursor = conn.cursor()

# Create employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY,
    emp_name TEXT NOT NULL,
    department TEXT,
    salary INTEGER,
    hire_date TEXT
)
""")

# Create duplicate_records table
cursor.execute("""
CREATE TABLE IF NOT EXISTS duplicate_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    department TEXT
)
""")

# Create table for common records
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees_a (
    emp_id INTEGER,
    emp_name TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees_b (
    emp_id INTEGER,
    emp_name TEXT
)
""")

# Insert sample employee data only once
cursor.execute("SELECT COUNT(*) FROM employees")

if cursor.fetchone()[0] == 0:
    today = date.today()

    employees = [
        (1, "Rahul", "IT", 80000, today.isoformat()),
        (2, "Priya", "HR", 60000, (today - timedelta(days=40)).isoformat()),
        (3, "Amit", "IT", 75000, (today - timedelta(days=100)).isoformat()),
        (4, "Neha", "Finance", 50000, (today - timedelta(days=200)).isoformat()),
        (5, "Karan", "IT", 90000, (today - timedelta(days=20)).isoformat()),
        (6, "Pooja", "HR", 60000, (today - timedelta(days=300)).isoformat()),
        (7, "Rohan", "Finance", 70000, (today - timedelta(days=10)).isoformat())
    ]

    cursor.executemany("""
    INSERT INTO employees
    VALUES (?, ?, ?, ?, ?)
    """, employees)


# Insert duplicate records only once
cursor.execute("SELECT COUNT(*) FROM duplicate_records")

if cursor.fetchone()[0] == 0:
    duplicate_data = [
        ("Rahul", "IT"),
        ("Priya", "HR"),
        ("Rahul", "IT"),
        ("Amit", "Finance"),
        ("Priya", "HR"),
        ("Neha", "IT")
    ]

    cursor.executemany("""
    INSERT INTO duplicate_records (name, department)
    VALUES (?, ?)
    """, duplicate_data)


# Insert common records data only once
cursor.execute("SELECT COUNT(*) FROM employees_a")

if cursor.fetchone()[0] == 0:
    cursor.executemany("""
    INSERT INTO employees_a VALUES (?, ?)
    """, [
        (1, "Rahul"),
        (2, "Priya"),
        (3, "Amit")
    ])

if cursor.execute("SELECT COUNT(*) FROM employees_b").fetchone()[0] == 0:
    cursor.executemany("""
    INSERT INTO employees_b VALUES (?, ?)
    """, [
        (2, "Priya"),
        (3, "Amit"),
        (4, "Neha")
    ])

conn.commit()


# 1. Find Nth highest salary
print("\n1. Find Nth Highest Salary")

n = 2  # Change this value to find another rank

cursor.execute("""
SELECT DISTINCT salary
FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET ?
""", (n - 1,))

result = cursor.fetchone()

if result:
    print(n, "Highest Salary:", result[0])
else:
    print("Salary rank not found")


# 2. Remove duplicate records
print("\n2. Remove Duplicate Records")

cursor.execute("SELECT COUNT(*) FROM duplicate_records")
before = cursor.fetchone()[0]

cursor.execute("""
DELETE FROM duplicate_records
WHERE id NOT IN (
    SELECT MIN(id)
    FROM duplicate_records
    GROUP BY name, department
)
""")

conn.commit()

cursor.execute("SELECT COUNT(*) FROM duplicate_records")
after = cursor.fetchone()[0]

print("Records before removing duplicates:", before)
print("Duplicate records removed:", before - after)
print("Records after removing duplicates:", after)

cursor.execute("""
SELECT name, department
FROM duplicate_records
""")

for row in cursor.fetchall():
    print(row)


# 3. Find records common in two tables
print("\n3. Records Common in Two Tables")

cursor.execute("""
SELECT emp_id, emp_name FROM employees_a
INTERSECT
SELECT emp_id, emp_name FROM employees_b
""")

for row in cursor.fetchall():
    print(row)


# 4. Find employees hired in last 6 months
print("\n4. Employees Hired in Last 6 Months")

six_months_ago = date.today() - timedelta(days=183)

cursor.execute("""
SELECT emp_name, hire_date
FROM employees
WHERE date(hire_date) >= date(?)
AND date(hire_date) <= date('now', 'localtime')
""", (six_months_ago.isoformat(),))

results = cursor.fetchall()

if results:
    for row in results:
        print(row[0], "-", row[1])
else:
    print("No employees hired in the last 6 months")


# 5. Find continuous duplicate values
print("\n5. Find Continuous Duplicate Values")

cursor.execute("DROP TABLE IF EXISTS attendance")

cursor.execute("""
CREATE TABLE attendance (
    id INTEGER PRIMARY KEY,
    employee_name TEXT
)
""")

attendance_data = [
    (1, "Rahul"),
    (2, "Rahul"),
    (3, "Rahul"),
    (4, "Priya"),
    (5, "Amit"),
    (6, "Amit"),
    (7, "Neha"),
    (8, "Neha"),
    (9, "Neha"),
    (10, "Neha")
]

cursor.executemany("""
INSERT INTO attendance VALUES (?, ?)
""", attendance_data)

cursor.execute("""
SELECT employee_name, COUNT(*) AS consecutive_count
FROM (
    SELECT
        employee_name,
        id - ROW_NUMBER() OVER (
            PARTITION BY employee_name
            ORDER BY id
        ) AS grp
    FROM attendance
)
GROUP BY employee_name, grp
HAVING COUNT(*) > 1
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1], "continuous occurrences")


# Close connection
conn.close()

print("\nAll Advanced SQL Tasks Completed Successfully!")
