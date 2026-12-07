
# 1. Print numbers from 1 to 10
for i in range(1, 11):
    print(i)

print("\n--------------------")

# 2. Multiplication table
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

print("\n--------------------")

# 3. Factorial of a number
num = int(input("Enter a number: "))
fact = 1
for i in range(1, num + 1):
    fact *= i
print("Factorial =", fact)

print("\n--------------------")

# 4. Fibonacci series
n = int(input("Enter number of terms: "))
a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

print("\n--------------------")

# 5. Check prime number
num = int(input("Enter a number: "))
if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime Number")
else:
    print("Not Prime")

print("\n--------------------")

# 6. Reverse a number
num = int(input("Enter a number: "))
reverse = 0
while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10
print("Reverse =", reverse)

print("\n--------------------")

# 7. Count digits in a number
num = int(input("Enter a number: "))
count = 0
if num == 0:
    count = 1
else:
    while num > 0:
        count += 1
        num //= 10
print("Total digits =", count)

print("\n--------------------")

# 8. Sum of even numbers from 1 to 100
total = 0
for i in range(2, 101, 2):
    total += i
print("Sum of even numbers =", total)


print("\n--------------------")

# 9. Pyramid pattern
rows = int(input("Enter number of rows: "))
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))

print("\n--------------------")

# 10. Find divisors of a number
num = int(input("Enter a number: "))
print("Divisors are:")
for i in range(1, num + 1):
    if num % i == 0:
        print(i)
