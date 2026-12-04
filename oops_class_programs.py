print("OOPS PROGRAMS STARTED")
# ==========================================
# 1. Car Class
# ==========================================

class Car:
    def __init__(self, brand, model, speed):
        self.brand = brand
        self.model = model
        self.speed = speed

    def accelerate(self):
        self.speed += 10
        print("Speed after acceleration:", self.speed)

    def brake(self):
        self.speed -= 10
        if self.speed < 0:
            self.speed = 0
        print("Speed after braking:", self.speed)


car1 = Car("Toyota", "Fortuner", 50)
print("\n--- Car Details ---")
print(car1.brand, car1.model, car1.speed)
car1.accelerate()
car1.brake()


# ==========================================
# 2. BankAccount Class
# ==========================================

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)
        print("Total Balance:", self.balance)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance!")

        print("Remaining Balance:", self.balance)


account = BankAccount(5000)
print("\n--- Bank Account ---")
account.deposit(2000)
account.withdraw(1000)


# ==========================================
# 3. Student Class
# ==========================================

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_average(self):
        average = sum(self.marks) / len(self.marks)
        print("Student Name:", self.name)
        print("Average Marks:", average)


student1 = Student("Rahul", [80, 75, 90])
print("\n--- Student Details ---")
student1.calculate_average()


# ==========================================
# 4. Rectangle Class
# ==========================================

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        print("Area:", self.length * self.breadth)

    def perimeter(self):
        print("Perimeter:", 2 * (self.length + self.breadth))


rect = Rectangle(10, 5)
print("\n--- Rectangle ---")
rect.area()
rect.perimeter()


# ==========================================
# 5. Employee Class
# ==========================================

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_salary(self):
        print("Employee Name:", self.name)
        print("Monthly Salary:", self.salary)
        print("Annual Salary:", self.salary * 12)


emp = Employee("Amit", 30000)
print("\n--- Employee Details ---")
emp.display_salary()


# ==========================================
# 6. Book Class
# ==========================================

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_details(self):
        print("Book Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)


book1 = Book("Python Programming", "John", 500)
print("\n--- Book Details ---")
book1.display_details()


# ==========================================
# 7. Circle Class
# ==========================================

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        print("Area:", 3.14 * self.radius * self.radius)

    def circumference(self):
        print("Circumference:", 2 * 3.14 * self.radius)


circle1 = Circle(7)
print("\n--- Circle ---")
circle1.area()
circle1.circumference()


# ==========================================
# 8. Laptop Class
# ==========================================

class Laptop:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def apply_discount(self, discount):
        discount_amount = self.price * discount / 100
        final_price = self.price - discount_amount

        print("Laptop Brand:", self.brand)
        print("Original Price:", self.price)
        print("Discount:", discount, "%")
        print("Final Price:", final_price)


laptop1 = Laptop("HP", 50000)
print("\n--- Laptop Details ---")
laptop1.apply_discount(10)


# ==========================================
# 9. Flight Class
# ==========================================

class Flight:
    def __init__(self, flight_name, total_seats):
        self.flight_name = flight_name
        self.total_seats = total_seats
        self.booked_seats = 0

    def book_seat(self):
        if self.booked_seats < self.total_seats:
            self.booked_seats += 1
            print("Seat Booked Successfully!")
        else:
            print("No Seats Available!")

    def display_seats(self):
        print("Flight:", self.flight_name)
        print("Available Seats:",
              self.total_seats - self.booked_seats)


flight1 = Flight("Air India", 3)
print("\n--- Flight Booking ---")
flight1.book_seat()
flight1.book_seat()
flight1.display_seats()


# ==========================================
# 10. Shop Class
# ==========================================

class Shop:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(product, "Added Successfully!")

    def list_products(self):
        print("Available Products:")
        for product in self.products:
            print("-", product)


shop1 = Shop()
print("\n--- Shop Products ---")
shop1.add_product("Laptop")
shop1.add_product("Mobile")
shop1.add_product("Keyboard")
shop1.list_products()


# ==========================================
# END OF ALL 10 OOPS PROGRAMS
# ==========================================
