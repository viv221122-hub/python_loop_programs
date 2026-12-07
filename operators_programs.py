print("OPERATORS PROGRAM STARTED")
# ================= OPERATORS PROGRAMS =================

# 1. Calculate the remainder of two numbers
def calculate_remainder():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    if num2 != 0:
        print("Remainder:", num1 % num2)
    else:
        print("Cannot divide by zero.")


# 2. Check if a number is even or odd
def check_even_odd():
    num = int(input("Enter a number: "))

    if num % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")


# 3. Compare two numbers and print the larger one
def compare_numbers():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    if num1 > num2:
        print("Larger Number:", num1)
    elif num2 > num1:
        print("Larger Number:", num2)
    else:
        print("Both numbers are equal.")


# 4. Calculate square and cube of a number
def square_cube():
    num = int(input("Enter a number: "))

    print("Square:", num ** 2)
    print("Cube:", num ** 3)


# 5. Check if two entered numbers are equal
def check_equal():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    print("Are numbers equal?", num1 == num2)


# 6. Check if both numbers are positive
def check_positive():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = num1 > 0 and num2 > 0

    print("Both numbers are positive:", result)


# 7. Convert float to integer
def float_to_integer():
    num = float(input("Enter a float number: "))

    result = int(num)

    print("Integer Value:", result)


# 8. Convert string to integer and multiply by 10
def string_to_integer():
    num = input("Enter a number as string: ")

    result = int(num) * 10

    print("Result after multiplying by 10:", result)


# 9. Use AND and OR operators
def logical_operators():
    age = int(input("Enter your age: "))
    marks = int(input("Enter your marks: "))

    if age >= 18 and marks >= 50:
        print("AND: Both conditions are True.")
    else:
        print("AND: One or both conditions are False.")

    if age >= 18 or marks >= 50:
        print("OR: At least one condition is True.")
    else:
        print("OR: Both conditions are False.")


# 10. Print quotient and remainder separately
def quotient_remainder():
    num1 = int(input("Enter dividend: "))
    num2 = int(input("Enter divisor: "))

    if num2 != 0:
        quotient = num1 // num2
        remainder = num1 % num2

        print("Quotient:", quotient)
        print("Remainder:", remainder)
    else:
        print("Cannot divide by zero.")


# ================= MAIN MENU =================

while True:
    print("\n===== PYTHON OPERATORS PROGRAMS =====")

    print("1. Calculate Remainder")
    print("2. Check Even or Odd")
    print("3. Compare Two Numbers")
    print("4. Calculate Square and Cube")
    print("5. Check Equal Numbers")
    print("6. Check Both Numbers Positive")
    print("7. Convert Float to Integer")
    print("8. Convert String to Integer")
    print("9. AND and OR Operators")
    print("10. Quotient and Remainder")
    print("0. Exit")

    choice = input("\nEnter your choice: ")

    try:
        if choice == "1":
            calculate_remainder()
        elif choice == "2":
            check_even_odd()
        elif choice == "3":
            compare_numbers()
        elif choice == "4":
            square_cube()
        elif choice == "5":
            check_equal()
        elif choice == "6":
            check_positive()
        elif choice == "7":
            float_to_integer()
        elif choice == "8":
            string_to_integer()
        elif choice == "9":
            logical_operators()
        elif choice == "10":
            quotient_remainder()
        elif choice == "0":
            print("Program exited successfully!")
            break
        else:
            print("Invalid choice! Please try again.")

    except ValueError:
        print("Please enter valid numeric values.")
