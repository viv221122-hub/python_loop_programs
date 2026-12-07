print("FUNCTION PROGRAM STARTED")
# 1. Function to check if a number is prime
def check_prime(num):
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True


# 2. Function to reverse a string
def reverse_string(string):
    return string[::-1]


# 3. Function to find factorial
def factorial(num):
    if num < 0:
        return "Factorial is not defined for negative numbers"

    fact = 1
    for i in range(1, num + 1):
        fact *= i

    return fact


# 4. Function to calculate simple interest
def simple_interest(p, r, t):
    return (p * r * t) / 100


# 5. Function to check if a word is palindrome
def check_palindrome(word):
    return word.lower() == word[::-1].lower()


# 6. Function to count vowels in a string
def count_vowels(string):
    count = 0

    for char in string.lower():
        if char in "aeiou":
            count += 1

    return count


# 7. Function to merge two lists
def merge_lists(list1, list2):
    return list1 + list2


# 8. Function to find GCD of two numbers
def find_gcd(a, b):
    while b:
        a, b = b, a % b

    return abs(a)


# 9. Function to find area of rectangle
def rectangle_area(length, width):
    return length * width


# 10. Function to check Armstrong number
def check_armstrong(num):
    if num < 0:
        return False

    digits = str(num)
    power = len(digits)

    total = sum(int(digit) ** power for digit in digits)

    return total == num


# Main Menu
while True:
    print("\n===== PYTHON FUNCTION PROGRAMS =====")
    print("1. Check Prime Number")
    print("2. Reverse a String")
    print("3. Find Factorial")
    print("4. Calculate Simple Interest")
    print("5. Check Palindrome")
    print("6. Count Vowels")
    print("7. Merge Two Lists")
    print("8. Find GCD")
    print("9. Area of Rectangle")
    print("10. Check Armstrong Number")
    print("0. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        num = int(input("Enter a number: "))
        if check_prime(num):
            print(num, "is a Prime Number")
        else:
            print(num, "is not a Prime Number")

    elif choice == "2":
        string = input("Enter a string: ")
        print("Reversed String:", reverse_string(string))

    elif choice == "3":
        num = int(input("Enter a number: "))
        print("Factorial:", factorial(num))

    elif choice == "4":
        p = float(input("Enter principal amount: "))
        r = float(input("Enter rate: "))
        t = float(input("Enter time: "))
        print("Simple Interest:", simple_interest(p, r, t))

    elif choice == "5":
        word = input("Enter a word: ")
        if check_palindrome(word):
            print(word, "is a Palindrome")
        else:
            print(word, "is not a Palindrome")

    elif choice == "6":
        string = input("Enter a string: ")
        print("Total Vowels:", count_vowels(string))

    elif choice == "7":
        list1 = input("Enter first list elements separated by space: ").split()
        list2 = input("Enter second list elements separated by space: ").split()
        print("Merged List:", merge_lists(list1, list2))

    elif choice == "8":
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("GCD:", find_gcd(a, b))

    elif choice == "9":
        length = float(input("Enter length: "))
        width = float(input("Enter width: "))
        print("Area of Rectangle:", rectangle_area(length, width))

    elif choice == "10":
        num = int(input("Enter a number: "))
        if check_armstrong(num):
            print(num, "is an Armstrong Number")
        else:
            print(num, "is not an Armstrong Number")

    elif choice == "0":
        print("Program exited successfully!")
        break

    else:
        print("Invalid choice! Please try again.")
