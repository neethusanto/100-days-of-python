
# =======================
# Day 8: Loop Programs
# -======================

print("----- SUM OF NUMBERS -----")
n = int(input("Enter a number: "))
total = 0

for i in range(1, n + 1):
    total += i
print("Sum:", total)


print("\n----- MULTIPLICATION TABLE -----")
num = int(input("Enter number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)