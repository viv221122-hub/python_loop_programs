
# 1. Custom Math Module
# Custom functions in the same file

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

print("1. Custom Math Module")
print("Addition:", add(10, 5))
print("Subtraction:", subtract(10, 5))


# 2. String Operations Module
def uppercase(text):
    return text.upper()

def lowercase(text):
    return text.lower()

def reverse(text):
    return text[::-1]

print("\n2. String Operations")
text = input("Enter a string: ")
print("Uppercase:", uppercase(text))
print("Lowercase:", lowercase(text))
print("Reverse:", reverse(text))
print("Length:", len(text))


# 3. Generate 5 Random Integers
import random

print("\n3. Five Random Integers")
for i in range(5):
    print(random.randint(1, 100))


# 4. Display Current Date and Time
import datetime

print("\n4. Current Date and Time")
now = datetime.datetime.now()
print("Date:", now.date())
print("Time:", now.time())


# 5. Factorial Using Math Module
import math

print("\n5. Factorial")
num = int(input("Enter a number: "))
print("Factorial:", math.factorial(num))


# 6. Shapes Package - Circle and Rectangle
print("\n6. Shapes - Circle and Rectangle")

radius = float(input("Enter circle radius: "))
circle_area = math.pi * radius * radius
print("Circle Area:", circle_area)

length = float(input("Enter rectangle length: "))
width = float(input("Enter rectangle width: "))
rectangle_area = length * width
print("Rectangle Area:", rectangle_area)


# 7. Import Multiple Functions and Use Them
print("\n7. Multiple Functions")
a = 20
b = 10

print("Addition:", add(a, b))
print("Subtraction:", subtract(a, b))
print("Multiplication:", a * b)
print("Division:", a / b)


# 8. Shuffle a List
print("\n8. Shuffle List")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Original List:", numbers)

random.shuffle(numbers)
print("Shuffled List:", numbers)


# 9. Difference Between Two Dates
print("\n9. Difference Between Two Dates")

date1 = datetime.date(2026, 1, 1)
date2 = datetime.date(2026, 12, 3)

difference = date2 - date1
print("Difference in Days:", difference.days)


# 10. List Files Using OS Module
import os

print("\n10. List Files in Directory")

folder = input("Enter directory path (press Enter for current folder): ")

if folder == "":
    folder = "."

if os.path.exists(folder):
    files = os.listdir(folder)

    for file in files:
        print(file)
else:
    print("Directory does not exist!")
