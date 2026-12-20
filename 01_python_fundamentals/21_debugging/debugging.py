# 1. What is Debugging?
# Debugging is the process of finding, understanding, and fixing errors (bugs) in a program.

# # Example:
# a = 10
# b = 0
# result = a / b
# print(result)

# Problem: This code produces a ZeroDivisionError because division by zero is not allowed.

# Corrected code:
a = 10
b = 2
result = a / b
print(result)


# 2. Three Major Types of Errors

# A. Syntax Error
# When Python rules or syntax are voilated.
# if 10 > 5
#     print("Yes")

# Error: Missing colon(:).

# Correct:
if 10 > 5:
    print("Yes")

# B. Runtime Error
# An error that occurs while the program is executing.

# numbers = [10, 20, 30]

# print(numbers[5])

# Error: IndexError

# C. Logical Error
# Code runs sucessfully but produces an incorrect result.
length = 10
width = 5

area = length + width

print(area)

# Output: 15
# Expected output: 50
# Correct: length * width

# 4. Your First Debugging Exercise
# Find and fix all three errors in this program:

age = input("Enter your age: ")

# if age >= 18
#      print("You are eligible")

# else:
#     print("You are not eligible")


age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible")

else:
    print("You are not eligible.")