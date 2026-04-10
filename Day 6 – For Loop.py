# ==================================
# Day 6: For Loop
# ==================================

print("----- BASIC FOR LOOP -----")

for i in range(1, 6):
    print(i)


print("\n----- PRINT STRING MULTIPLE TIMES -----")

for i in range(5):
    print("Python")


print("\n----- SUM OF NUMBERS -----")

n = int(input("Enter a number: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)


print("\n----- MULTIPLICATION TABLE -----")

num = int(input("Enter number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


print("\n----- PATTERN -----")

for i in range(1, 6):
    print("*" * i)