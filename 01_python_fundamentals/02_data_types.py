# Data Types

print(len("Hello"))

# Subscripting
print("Hello"[0])
print("Hello"[-1])

# String
print("123" + "345") # Concatenation

# Integer = Whole number
print(123 + 345)

# Large Integers
print(123456789)
print(123_456_789)
print(123,456,789)

# Float = Floating Point Number
print(3.14159)

# Boolean
print(True)
print(False)

# Type Error, Checking and Conversion

# TypeError
# len(123)

# No Type Error
len("Hello")

print(type("abc"))
print(type(123))
print(type(3.14))
print(type(True))

print("123" + "456")
print(int("123") + int("456"))
print(int("123"))

# Type conversion
int()
float()
str()
bool()

name_of_the_user = input("Enter your  name") # str
length_of_name = len(name_of_the_user) # int

print(type("Number of letters in your name: "))
print(type(length_of_name))

print("Number of letters in your name: " + str(length_of_name))

# Mathematical Operations
print("My age: " + str(12))
print(123 + 456)
print(7 - 3)
print(3 * 2)
print(5 / 3)
print(5 // 3)
print(2**3)

# PEMDASLR Order
# ()
# **
# * OR /
# + OR -

# Outputs 7
print(3 * 3 + 3 / 3 - 3)

# Outputs 3
print(3 * (3 + 3) / 3- 3)


# Number Manipulation

bmi = 84 / 1.65 ** 2

# Original Float with decimal places
print(bmi)

# Flooring the number by converting it into int
print(int(bmi))

# Rounding the number into a whole number
print(round(bmi))

# Rounding only to 2 decimal places
print(round(bmi, 2))


## Accumulate
score = 0

# User scores a point
score += 1
print(score)

#Also
score -= 1
score *= 2
score /= 2

score = 0
height = 1.8
is_winning = True

print(f"Your score is = {score}, your height is {height}. You are winning is {is_winning}")
