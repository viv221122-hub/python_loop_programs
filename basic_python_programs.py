print("BASIC PYTHON PROGRAM STARTED")
# ================= BASIC PYTHON PROGRAMS =================

# 1. Print name, age, and city in one line
def print_details():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    city = input("Enter your city: ")

    print(f"My name is {name}, I am {age} years old and I live in {city}.")


# 2. Take two numbers and print their sum
def calculate_sum():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("Sum:", num1 + num2)


# 3. Convert Celsius to Fahrenheit
def celsius_to_fahrenheit():
    celsius = float(input("Enter temperature in Celsius: "))

    fahrenheit = (celsius * 9/5) + 32

    print("Temperature in Fahrenheit:", fahrenheit)


# 4. Store name in a variable and print uppercase
def uppercase_name():
    name = input("Enter your name: ")

    print("Uppercase Name:", name.upper())


# 5. Calculate age from birth year
def calculate_age():
    birth_year = int(input("Enter your birth year: "))

    current_year = 2026
    age = current_year - birth_year

    print("Your age is:", age)


# 6. Swap values of two variables
def swap_variables():
    a = input("Enter first value: ")
    b = input("Enter second value: ")

    print("Before Swapping:")
    print("A =", a)
    print("B =", b)

    a, b = b, a

    print("After Swapping:")
    print("A =", a)
    print("B =", b)


# 7. Calculate area of a rectangle
def rectangle_area():
    length = float(input("Enter rectangle length: "))
    width = float(input("Enter rectangle width: "))

    area = length * width

    print("Area of Rectangle:", area)


# 8. Check if a number is positive or negative
def check_positive_negative():
    num = float(input("Enter a number: "))

    if num > 0:
        print("Positive Number")
    elif num < 0:
        print("Negative Number")
    else:
        print("Zero")


# 9. Calculate average of two numbers
def calculate_average():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    average = (num1 + num2) / 2

    print("Average:", average)


# ================= MAIN MENU =================

while True:
    print("\n===== BASIC PYTHON PROGRAMS =====")

    print("1. Print Name, Age and City")
    print("2. Calculate Sum of Two Numbers")
    print("3. Celsius to Fahrenheit")
    print("4. Print Name in Uppercase")
    print("5. Calculate Age from Birth Year")
    print("6. Swap Two Variables")
    print("7. Area of Rectangle")
    print("8. Check Positive or Negative")
    print("9. Average of Two Numbers")
    print("0. Exit")

    choice = input("\nEnter your choice: ")

    try:
        if choice == "1":
            print_details()
        elif choice == "2":
            calculate_sum()
        elif choice == "3":
            celsius_to_fahrenheit()
        elif choice == "4":
            uppercase_name()
        elif choice == "5":
            calculate_age()
        elif choice == "6":
            swap_variables()
        elif choice == "7":
            rectangle_area()
        elif choice == "8":
            check_positive_negative()
        elif choice == "9":
            calculate_average()
        elif choice == "0":
            print("Program exited successfully!")
            break
        else:
            print("Invalid choice! Please try again.")

    except ValueError:
        print("Please enter valid numeric values.")
