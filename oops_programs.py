
# 1. Animal Base Class and Dog, Cat Subclasses

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

print("1. Animal Inheritance")
d = Dog()
c = Cat()
d.sound()
c.sound()


# 2. Vehicle -> Car -> ElectricCar

class Vehicle:
    def start(self):
        print("Vehicle is starting")

class Car(Vehicle):
    def drive(self):
        print("Car is driving")

class ElectricCar(Car):
    def charge(self):
        print("Electric car is charging")

print("\n2. Vehicle Hierarchy")
e = ElectricCar()
e.start()
e.drive()
e.charge()


# 3. Method Overriding

class Parent:
    def show(self):
        print("This is Parent class")

class Child(Parent):
    def show(self):
        print("This is Child class")

print("\n3. Method Overriding")
obj = Child()
obj.show()


# 4. Multiple Inheritance

class Father:
    def father_property(self):
        print("Father has a house")

class Mother:
    def mother_property(self):
        print("Mother has a car")

class Child(Father, Mother):
    def child_property(self):
        print("Child has both properties")

print("\n4. Multiple Inheritance")
obj = Child()
obj.father_property()
obj.mother_property()
obj.child_property()


# 5. Polymorphic Function with Different Shapes

class Circle:
    def area(self):
        return 3.14 * 5 * 5

class Rectangle:
    def area(self):
        return 10 * 5

class Triangle:
    def area(self):
        return 0.5 * 10 * 5

def calculate_area(shape):
    print("Area:", shape.area())

print("\n5. Polymorphism")
calculate_area(Circle())
calculate_area(Rectangle())
calculate_area(Triangle())


# 6. Bank System with SavingsAccount and CurrentAccount

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def show_balance(self):
        print("Balance:", self.balance)

class SavingsAccount(BankAccount):
    def add_interest(self):
        self.balance += self.balance * 0.05
        print("Savings Interest Added")

class CurrentAccount(BankAccount):
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")

print("\n6. Bank System")
s = SavingsAccount(10000)
s.add_interest()
s.show_balance()

cur = CurrentAccount(5000)
cur.withdraw(1000)
cur.show_balance()


# 7. Private Attributes with Getter and Setter

class Student:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age > 0:
            self.__age = age

print("\n7. Getter and Setter")
student = Student("Vivek", 21)

print("Name:", student.get_name())
print("Age:", student.get_age())

student.set_name("Rahul")
student.set_age(22)

print("Updated Name:", student.get_name())
print("Updated Age:", student.get_age())


# 8. Teacher and Student Class Inheritance

class Person:
    def __init__(self, name):
        self.name = name

class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")

class Student(Person):
    def study(self):
        print(self.name, "is studying")

print("\n8. Teacher and Student Inheritance")
t = Teacher("Mr. Sharma")
st = Student("Vivek")

t.teach()
st.study()


# 9. MusicPlayer and Spotify Method Overriding

class MusicPlayer:
    def play(self):
        print("Playing music")

class Spotify(MusicPlayer):
    def play(self):
        print("Playing music on Spotify")

print("\n9. Music Player Overriding")
music = MusicPlayer()
spotify = Spotify()

music.play()
spotify.play()


# 10. Demonstrate super() in Inheritance

class Parent:
    def __init__(self):
        print("Parent constructor called")

    def display(self):
        print("Parent display method")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child constructor called")

    def display(self):
        super().display()
        print("Child display method")

print("\n10. Use of super()")
obj = Child()
obj.display()
