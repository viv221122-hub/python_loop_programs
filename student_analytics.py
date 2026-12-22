print("Student Analytics Program")
import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    marks INTEGER NOT NULL
)
""")

# Insert sample data
cursor.execute("SELECT COUNT(*) FROM students")
count = cursor.fetchone()[0]

if count == 0:
    students = [
        ("Rahul", "Computer", 85),
        ("Amit", "IT", 75),
        ("Priya", "Computer", 90),
        ("Neha", "IT", 65),
        ("Rohan", "Mechanical", 80),
        ("Pooja", "Computer", 95),
        ("Karan", "Mechanical", 60)
    ]

    cursor.executemany("""
    INSERT INTO students (name, department, marks)
    VALUES (?, ?, ?)
    """, students)

conn.commit()

# 1. Count total number of students
cursor.execute("SELECT COUNT(*) FROM students")
total = cursor.fetchone()[0]

print("\n1. Total Number of Students:", total)

# 2. Find average marks of students
cursor.execute("SELECT AVG(marks) FROM students")
average = cursor.fetchone()[0]

print("\n2. Average Marks:", round(average, 2))

# 3. Find highest and lowest marks
cursor.execute("""
SELECT MAX(marks), MIN(marks)
FROM students
""")

highest, lowest = cursor.fetchone()

print("\n3. Highest Marks:", highest)
print("   Lowest Marks:", lowest)

# 4. Department-wise average marks
cursor.execute("""
SELECT department, AVG(marks)
FROM students
GROUP BY department
""")

print("\n4. Department-wise Average Marks:")

for department, avg_marks in cursor.fetchall():
    print(department, ":", round(avg_marks, 2))

# 5. Display departments where average marks > 70
cursor.execute("""
SELECT department, AVG(marks)
FROM students
GROUP BY department
HAVING AVG(marks) > 70
""")

print("\n5. Departments with Average Marks > 70:")

for department, avg_marks in cursor.fetchall():
    print(department, ":", round(avg_marks, 2))

# Close connection
conn.close()
