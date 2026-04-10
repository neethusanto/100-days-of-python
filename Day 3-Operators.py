# ==================================
# Day 3: Python Operators (Full Code)
# ==================================

print("----- ARITHMETIC OPERATORS -----")

a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** b)


print("\n----- ASSIGNMENT OPERATORS -----")

x = 5
print("Initial value:", x)

x += 3
print("x += 3:", x)

x -= 2
print("x -= 2:", x)

x *= 4
print("x *= 4:", x)

x /= 2
print("x /= 2:", x)


print("\n----- COMPARISON OPERATORS -----")

p = 10
q = 20

print("p == q:", p == q)
print("p != q:", p != q)
print("p > q:", p > q)
print("p < q:", p < q)
print("p >= q:", p >= q)
print("p <= q:", p <= q)


print("\n----- LOGICAL OPERATORS -----")

a = True
b = False

print("AND:", a and b)
print("OR:", a or b)
print("NOT a:", not a)


print("\n----- IDENTITY OPERATORS -----")

list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print("list1 is list2:", list1 is list2)
print("list1 is list3:", list1 is list3)
print("list1 is not list2:", list1 is not list2)


print("\n----- MEMBERSHIP OPERATORS -----")

nums = [1, 2, 3, 4]

print("2 in nums:", 2 in nums)
print("5 not in nums:", 5 not in nums)


print("\n----- BITWISE OPERATORS -----")

a = 5   # 0101
b = 3   # 0011

print("AND (&):", a & b)
print("OR (|):", a | b)
print("XOR (^):", a ^ b)
print("NOT (~a):", ~a)
print("Left Shift (a << 1):", a << 1)
print("Right Shift (a >> 1):", a >> 1)


print("\n----- MINI PROGRAMS -----")

# Program 1: Simple Calculator
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Cannot divide by zero")


# Program 2: Even or Odd Checker
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# Program 3: Largest of Two Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("Largest:", a)
else:
    print("Largest:", b)