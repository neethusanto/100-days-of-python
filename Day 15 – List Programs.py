# =========================
# Day 15: List Programs
# =========================

nums = [5, 10, 15, 20]

print("Sum:", sum(nums))
print("Max:", max(nums))
print("Min:", min(nums))

# Find even numbers
for n in nums:
    if n % 2 == 0:
        print("Even:", n)