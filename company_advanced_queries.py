print("Company Advanced Queries Program")
import sqlite3

# Connect to existing company database
conn = sqlite3.connect("company_db.db")
cursor = conn.cursor()

# 1. Find employees earning more than average salary
print("\n1. Employees Earning More Than Average Salary")

cursor.execute("""
SELECT emp_name, salary
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
)
""")

for row in cursor.fetchall():
    print(row[0], "-", row[1])

# 2. Find department with highest total salary
print("\n2. Department With Highest Total Salary")

cursor.execute("""
SELECT departments.dept_name, SUM(employees.salary) AS total_salary
FROM departments
INNER JOIN employees
ON departments.dept_id = employees.dept_id
GROUP BY departments.dept_id, departments.dept_name
ORDER BY total_salary DESC
LIMIT 1
""")

result = cursor.fetchone()

if result:
    print(result[0], "-", result[1])
else:
    print("No department found")

# 3. Display employee with second highest salary
print("\n3. Employee With Second Highest Salary")

cursor.execute("""
SELECT emp_name, salary
FROM employees
WHERE salary = (
    SELECT MAX(salary)
    FROM employees
    WHERE salary < (
        SELECT MAX(salary)
        FROM employees
    )
)
""")

results = cursor.fetchall()

if results:
    for row in results:
        print(row[0], "-", row[1])
else:
    print("Second highest salary not found")

# 4. Display employees working in same department as Amit
print("\n4. Employees Working in Same Department as Amit")

cursor.execute("""
SELECT emp_name, salary
FROM employees
WHERE dept_id = (
    SELECT dept_id
    FROM employees
    WHERE emp_name = 'Amit'
)
AND emp_name != 'Amit'
""")

results = cursor.fetchall()

if results:
    for row in results:
        print(row[0], "-", row[1])
else:
    print("No other employees found in Amit's department")

# Close database connection
conn.close()

print("\nAll queries executed successfully!")
