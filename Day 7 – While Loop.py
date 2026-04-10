# ==================================
# Day 7: While Loop
# ==================================

print("----- BASIC WHILE LOOP -----")

i = 1
while i <= 5:
    print(i)
    i += 1


print("\n----- COUNTDOWN -----")

n = 5
while n > 0:
    print(n)
    n -= 1


print("\n----- SUM USING WHILE -----")

num = int(input("Enter number: "))
i = 1
total = 0

while i <= num:
    total += i
    i += 1

print("Sum:", total)


print("\n----- NUMBER GUESSING GAME -----")

import random

secret = random.randint(1, 5)

while True:
    guess = int(input("Guess a number (1-5): "))

    if guess == secret:
        print("🎉 Correct!")
        break
    else:
        print("Try again")