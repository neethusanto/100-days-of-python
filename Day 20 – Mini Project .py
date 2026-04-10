# ==============================
# Day 20: Student Result System
# ==============================

marks = []

n = int(input("Enter number of subjects: "))

for i in range(n):
    m = int(input("Enter marks: "))
    marks.append(m)

total = sum(marks)
avg = total / n

print("Total:", total)
print("Average:", avg)

if avg >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")