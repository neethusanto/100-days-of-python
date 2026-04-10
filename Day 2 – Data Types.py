# ===============================
# Day 2: Python Data Types (Full)
# ===============================

print("----- NUMERIC TYPES -----")

# int
a = 10
print("Integer:", a, type(a))

# float
b = 3.14
print("Float:", b, type(b))

# complex
c = 2 + 3j
print("Complex:", c, type(c))


print("\n----- STRING TYPE -----")

# string
name = "Neethu"
print("String:", name, type(name))


print("\n----- BOOLEAN TYPE -----")

# boolean
is_active = True
print("Boolean:", is_active, type(is_active))


print("\n----- SEQUENCE TYPES -----")

# list (mutable)
nums = [1, 2, 3, 4]
print("List:", nums, type(nums))

# tuple (immutable)
t = (10, 20, 30)
print("Tuple:", t, type(t))

# range
r = range(5)
print("Range:", list(r), type(r))


print("\n----- SET TYPES -----")

# set
s = {1, 2, 2, 3}
print("Set (duplicates removed):", s, type(s))

# frozenset
fs = frozenset([1, 2, 3])
print("FrozenSet:", fs, type(fs))


print("\n----- DICTIONARY TYPE -----")

# dictionary
student = {
    "name": "Neethu",
    "age": 22,
    "marks": 90
}
print("Dictionary:", student, type(student))


print("\n----- TYPE CONVERSION -----")

# string to int and float
x = "100"
print("String to Int:", int(x))
print("String to Float:", float(x))

# int to string
y = 50
print("Int to String:", str(y), type(str(y)))


print("\n----- MINI PROGRAMS -----")

# Program 1: Check data type
value = input("Enter something: ")
print("You entered:", value)
print("Type is:", type(value))


# Program 2: Convert and add
num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

sum_result = int(num1) + int(num2)
print("Sum:", sum_result)


# Program 3: Boolean example
num = int(input("Enter a number: "))
print("Is number positive?", num > 0)