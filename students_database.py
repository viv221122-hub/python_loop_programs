print("STUDENT DATABASE OPERATIONS")
import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY,
    name VARCHAR(50),
    department VARCHAR(30),
    year INTEGER,
    marks INTEGER
)
""")

# Insert sample records
cursor.execute("SELECT COUNT(*) FROM students")
if cursor.fetchone()[0] == 0:
    students = [
        (1, "Rahul", "CSE", 2, 85),
        (2, "Priya", "IT", 3, 92),
        (3, "Amit", "CSE", 1, 68),
        (4, "Neha", "ECE", 2, 78),
        (5, "Karan", "CSE", 3, 95),
        (6, "Sneha", "IT", 1, 72),
        (7, "Rohit", "CSE", 2, 88)
    ]

    cursor.executemany("""
    INSERT INTO students VALUES (?, ?, ?, ?, ?)
    """, students)

conn.commit()


# 1. Display all student records
print("\n1. ALL STUDENT RECORDS")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)


# 2. Display only name and department
print("\n2. NAME AND DEPARTMENT")
cursor.execute("SELECT name, department FROM students")
for row in cursor.fetchall():
    print(row)


# 3. Find students with marks greater than 75
print("\n3. STUDENTS WITH MARKS GREATER THAN 75")
cursor.execute("SELECT * FROM students WHERE marks > 75")
for row in cursor.fetchall():
    print(row)


# 4. Display students from CSE department
print("\n4. CSE DEPARTMENT STUDENTS")
cursor.execute("SELECT * FROM students WHERE department = 'CSE'")
for row in cursor.fetchall():
    print(row)


# 5. Sort students by marks (descending)
print("\n5. STUDENTS SORTED BY MARKS")
cursor.execute("SELECT * FROM students ORDER BY marks DESC")
for row in cursor.fetchall():
    print(row)


# 6. Display top 3 scorers
print("\n6. TOP 3 SCORERS")
cursor.execute("SELECT * FROM students ORDER BY marks DESC LIMIT 3")
for row in cursor.fetchall():
    print(row)


# Close database connection
conn.close()
print("\nDatabase operations completed successfully!")
