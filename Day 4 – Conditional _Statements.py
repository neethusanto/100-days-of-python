# ==================================
# Day 4: Conditional Statements
# ==================================

print("----- IF STATEMENT -----")

num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")


print("\n----- IF-ELSE -----")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


print("\n----- IF-ELIF-ELSE -----")

marks = int(input("Enter marks: "))

if marks >= 90:
    print("Grade A+")
elif marks >= 75:
    print("Grade A")
elif marks >= 50:
    print("Grade B")
else:
    print("Fail")


print("\n----- NESTED IF -----")

age = int(input("Enter age: "))

if age >= 18:
    if age >= 60:
        print("Senior Citizen")
    else:
        print("Adult")
else:
    print("Minor")


print("\n----- MINI PROGRAM -----")

# Largest of three numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print("Largest:", a)
elif b > c:
    print("Largest:", b)
else:
    print("Largest:", c)