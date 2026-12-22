print("Company Database Program")
import sqlite3

# Connect to company database
conn = sqlite3.connect("company_db.db")
cursor = conn.cursor()

# Create departments table
cursor.execute("""
CREATE TABLE IF NOT EXISTS departments (
    dept_id INTEGER PRIMARY KEY,
    dept_name VARCHAR(50)
)
""")

# Create employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY,
    emp_name VARCHAR(50),
    dept_id INTEGER,
    salary INTEGER,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
)
""")

# Insert sample data only if tables are empty
cursor.execute("SELECT COUNT(*) FROM departments")
if cursor.fetchone()[0] == 0:
    departments = [
        (1, "IT"),
        (2, "HR"),
        (3, "Finance"),
        (4, "Marketing")
    ]

    cursor.executemany(
        "INSERT INTO departments VALUES (?, ?)",
        departments
    )

cursor.execute("SELECT COUNT(*) FROM employees")
if cursor.fetchone()[0] == 0:
    employees = [
        (101, "Rahul", 1, 60000),
        (102, "Priya", 1, 75000),
        (103, "Amit", 1, 45000),
        (104, "Neha", 2, 55000),
        (105, "Karan", 2, 40000),
        (106, "Pooja", 3, 80000),
        (107, "Rohan", 3, 65000),
        (108, "Sneha", None, 35000)
    ]

    cursor.executemany(
        "INSERT INTO employees VALUES (?, ?, ?, ?)",
        employees
    )

conn.commit()

# 1. Display employee name with department name
print("\n1. Employee Name with Department Name")

cursor.execute("""
SELECT employees.emp_name, departments.dept_name
FROM employees
INNER JOIN departments
ON employees.dept_id = departments.dept_id
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1])

# 2. Display employees earning more than 50,000
print("\n2. Employees Earning More Than 50000")

cursor.execute("""
SELECT emp_name, salary
FROM employees
WHERE salary > 50000
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1])

# 3. Display department-wise total salary
print("\n3. Department-wise Total Salary")

cursor.execute("""
SELECT departments.dept_name, SUM(employees.salary)
FROM departments
INNER JOIN employees
ON departments.dept_id = employees.dept_id
GROUP BY departments.dept_id, departments.dept_name
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1])

# 4. Display departments with more than 2 employees
print("\n4. Departments with More Than 2 Employees")

cursor.execute("""
SELECT departments.dept_name, COUNT(employees.emp_id)
FROM departments
INNER JOIN employees
ON departments.dept_id = employees.dept_id
GROUP BY departments.dept_id, departments.dept_name
HAVING COUNT(employees.emp_id) > 2
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1], "employees")

# 5. Display employees without a department
print("\n5. Employees Without a Department")

cursor.execute("""
SELECT emp_name, salary
FROM employees
WHERE dept_id IS NULL
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1])

# Close database connection
conn.close()

print("\nDatabase operations completed successfully!")
