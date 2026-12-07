print ("exception_handling_programs.py STARTED")
# ==========================================
# PYTHON EXCEPTION HANDLING PROGRAMS
# ==========================================

# 1. Handle Division by Zero Error
print("\n1. Division by Zero Error")

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
    print("Division:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")


# 2. Handle Invalid Integer Input
print("\n2. Invalid Integer Input")

try:
    num = int(input("Enter an integer: "))
    print("Number:", num)

except ValueError:
    print("Error: Please enter a valid integer!")


# 3. Handle File Not Found Error
print("\n3. File Not Found Error")

try:
    file = open("sample.txt", "r")
    print(file.read())
    file.close()

except FileNotFoundError:
    print("Error: File not found!")


# 4. Demonstrate Multiple Exception Blocks
print("\n4. Multiple Exception Blocks")

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
    print("Result:", result)

except ValueError:
    print("Error: Invalid input!")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed!")

except Exception as e:
    print("Other Error:", e)


# 5. Use Finally for Resource Cleanup
print("\n5. Finally for Resource Cleanup")

file = None

try:
    file = open("sample.txt", "r")
    print(file.read())

except FileNotFoundError:
    print("Error: File not found!")

finally:
    if file is not None:
        file.close()
    print("File resource cleanup completed.")


# 6. Custom Exception for Invalid Age
print("\n6. Custom Exception for Invalid Age")

class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise InvalidAgeError("Age must be 18 or above!")

    print("You are eligible.")

except InvalidAgeError as e:
    print("Error:", e)

except ValueError:
    print("Error: Enter a valid age!")


# 7. Handle IndexError
print("\n7. Handle IndexError")

my_list = [10, 20, 30, 40, 50]

try:
    index = int(input("Enter list index: "))
    print("Element:", my_list[index])

except IndexError:
    print("Error: List index out of range!")

except ValueError:
    print("Error: Enter a valid integer index!")


# 8. Handle All Possible Errors with Two Numbers
print("\n8. Handle Errors with Two Numbers")

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    print("Division:", a / b)

except ValueError:
    print("Error: Please enter valid integers!")

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except Exception as e:
    print("Unexpected Error:", e)


# 9. Log Errors to a File
print("\n9. Log Errors to a File")

import logging

logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
    print("Division:", result)

except (ValueError, ZeroDivisionError) as e:
    logging.error("An error occurred: %s", e)
    print("An error occurred. Check error.log for details.")


# 10. Validate Email Format
print("\n10. Email Validation")

import re

class InvalidEmailError(Exception):
    pass

try:
    email = input("Enter your email: ")

    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    if not re.match(pattern, email):
        raise InvalidEmailError("Invalid email format!")

    print("Valid Email Address.")

except InvalidEmailError as e:
    print("Error:", e)


print("\nAll 10 Exception Handling Programs Completed!")
