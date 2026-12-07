print("CONDITIONAL PROGRAM STARTED")
print("hello python!!")
# 1. Check if a person is eligible to vote
def check_voting_eligibility():
    age = int(input("Enter your age: "))

    if age >= 18:
        print("You are eligible to vote.")
    else:
        print("You are not eligible to vote.")


# 2. Grade calculator based on marks
def grade_calculator():
    marks = float(input("Enter your marks: "))

    if marks >= 90:
        print("Grade: A")
    elif marks >= 80:
        print("Grade: B")
    else:
        print("Grade: C")


# 3. Simulate a traffic light
def traffic_light():
    light = input("Enter traffic light color: ").lower()

    if light == "red":
        print("Stop")
    elif light == "yellow":
        print("Wait")
    elif light == "green":
        print("Go")
    else:
        print("Invalid traffic light color.")


# 4. ATM withdrawal check
def atm_withdrawal():
    balance = float(input("Enter your account balance: "))
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid withdrawal amount.")
    elif amount <= balance:
        balance -= amount
        print("Withdrawal successful!")
        print("Remaining balance:", balance)
    else:
        print("Insufficient balance.")


# 5. Check positive, negative, or zero
def check_number():
    num = float(input("Enter a number: "))

    if num > 0:
        print("Positive number")
    elif num < 0:
        print("Negative number")
    else:
        print("Zero")


# 6. Check if a number lies within a given range
def check_range():
    num = float(input("Enter a number: "))
    start = float(input("Enter range starting value: "))
    end = float(input("Enter range ending value: "))

    if start <= num <= end:
        print("Number lies within the range.")
    else:
        print("Number is outside the range.")


# 7. Username and password verification
def login_verification():
    username = input("Enter username: ")
    password = input("Enter password: ")

    correct_username = "admin"
    correct_password = "12345"

    if username == correct_username and password == correct_password:
        print("Login successful!")
    else:
        print("Invalid username or password.")


# 8. Electricity bill calculator
def electricity_bill():
    units = float(input("Enter electricity units consumed: "))

    if units < 0:
        print("Invalid units.")
        return

    if units <= 100:
        bill = units * 5
    elif units <= 200:
        bill = (100 * 5) + ((units - 100) * 7)
    else:
        bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)

    print("Total electricity bill: Rs.", bill)


# 9. Simple calculator
def simple_calculator():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    operator = input("Enter your choice: ")

    if operator == "1":
        print("Result:", num1 + num2)
    elif operator == "2":
        print("Result:", num1 - num2)
    elif operator == "3":
        print("Result:", num1 * num2)
    elif operator == "4":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero.")
    else:
        print("Invalid choice.")


# 10. Check type of triangle
def check_triangle():
    a = float(input("Enter first side: "))
    b = float(input("Enter second side: "))
    c = float(input("Enter third side: "))

    if a <= 0 or b <= 0 or c <= 0:
        print("Invalid triangle sides.")
    elif a + b <= c or a + c <= b or b + c <= a:
        print("Triangle cannot be formed.")
    elif a == b == c:
        print("Equilateral Triangle")
    elif a == b or b == c or a == c:
        print("Isosceles Triangle")
    else:
        print("Scalene Triangle")


# Main Menu
while True:
    print("\n===== CONDITIONAL STATEMENT PROGRAMS =====")
    print("1. Voting Eligibility")
    print("2. Grade Calculator")
    print("3. Traffic Light")
    print("4. ATM Withdrawal")
    print("5. Positive, Negative or Zero")
    print("6. Check Number Range")
    print("7. Username and Password Verification")
    print("8. Electricity Bill Calculator")
    print("9. Simple Calculator")
    print("10. Triangle Type")
    print("0. Exit")

    choice = input("\nEnter your choice: ")

    try:
        if choice == "1":
            check_voting_eligibility()
        elif choice == "2":
            grade_calculator()
        elif choice == "3":
            traffic_light()
        elif choice == "4":
            atm_withdrawal()
        elif choice == "5":
            check_number()
        elif choice == "6":
            check_range()
        elif choice == "7":
            login_verification()
        elif choice == "8":
            electricity_bill()
        elif choice == "9":
            simple_calculator()
        elif choice == "10":
            check_triangle()
        elif choice == "0":
            print("Program exited successfully!")
            break
        else:
            print("Invalid choice! Please try again.")

    except ValueError:
        print("Please enter valid numeric values.")
