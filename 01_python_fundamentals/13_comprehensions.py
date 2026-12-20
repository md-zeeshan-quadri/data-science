# 1. What are Python Comprehensions?

# Without comprehension
numbers = [1, 2, 3, 4, 5]

squares = []

for number in numbers:
    squares.append(number ** 2)

print(squares)


# With comprehension
numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]

print(squares)

# Notice: Both approaches produce the same result, but comprehension is more concise.

###################################################################################################
# 2. Types of Python Comprehensions
# There are four important types:

# 2.1. List Comprehension
# Creates a new list.
squares = [x ** 2 for x in range(1, 6)]

# 2.2. Dictionary Comprehension
# Creates a new dictionary.
squares = {x: x ** 2 for x in range(1, 6)}

# 2.3. Set comprehension
# Creates a set containing unique elements.
squares = {x ** 2 for x in range(1, 6)}

# 2.4. Generator Expression
# Creates a generator that produces values lazily.
squares = (x**2 for x in range(1, 6))
# ###################################################################################################

# 3. List Comprehension
# Example 1: Extract numbers
numbers = range(1, 11)

result = [x for x in numbers]

print(result)

# Example 2: Calculate squares
numbers = [2, 4, 6, 8]

squares = [x ** 2 for x in numbers]

print(squares)

# Example 3: Convert strings to uppercase
names = ["jEElani", "ZeeshAn", "MOHID", "mahir", "HasNaIn"]

uppercase_name = [name.upper() for name in names]

print(uppercase_name)
###################################################################################################

# 4. Conditional List Comprehension
# Example 1: Extract even numbers
numbers = range(1, 21)

even_numbers = [x for x in numbers if x % 2 == 0]

print(even_numbers)

# Example 2: Filter passing students
marks = [45, 78, 32, 90, 55, 28, 85]

passed = [mark for mark in marks if mark >= 40]

print(passed)

# Data Science Application: Filtering observations based on conditions is a fundamental part of data preprocessing.
###################################################################################################

# 5. If-Else Inside List Comprehension

# We can also use conditional expressions to transform values.
# Syntax:
#new_list = [
#    value_if_true if condition else value_if_false
#    for item in iterable
#]

# Example:
numbers = [1, 2, 3, 4, 5, 6]

result = [
    "Even" if x % 2 == 0 else "Odd"
    for x in numbers
]

print(result)
###################################################################################################

# 6. Dictionary Comprehension
# This is allows us to create dictionaries dynamically.
# Syntax:
#new_dictionary = {
#    key_expression: value_expression for item in iterable
#}

# Example 1: Number and square mapping
numbers = [1, 2, 3, 4, 5]

squares = {
    x: x ** 2
    for x in numbers
}

print(squares)

# Example 2: Filter dictionary values
students = {
    "Zeeshan": 85,
    "Jeelani": 90,
    "Mohid": 95,
    "Mahir": 98,
    "Hasnain": 100
}

passed_students = {
    name: marks
    for name, marks in students.items()
    if marks >= 40
}

print(passed_students)

# Data Science Application: Creating, mappings, transforming columns and preparing structured data.
###################################################################################################

# 7. Set Comprehension
# Set comprehension creates a set, which automatically removes duplicate elements.
# Syntax:
# new_set = {expression for item in iterable}
# Example:
numbers = [1, 2, 2, 3, 3, 4, 5, 5]

unique_squares = {x ** 2 for x in numbers}

print(unique_squares)

# Remember: Set do not guarantee a particular display order.
###################################################################################################

# 8. Generator Expressions
# This is useful when working with large amount of data.
# Syntax:
# generator = (expression for item in iterable)
# Example:
numbers = range(1, 6)

squares = (x ** 2 for x in numbers)

print(squares)

for value in squares:
    print(value)

# For large datasets, generators can help reduce memory consumption.
#################################################################################################

# 9. Nested List Comprehension
# A nested comprehension can process nested collections.
# Example:
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flattened = [
    number
    for row in matrix
    for number in row
]

print(flattened)

# This operation is called flattening a nested list.
###################################################################################################

# 10. Real-World Data Science Applications

# Example A: Data Preprocessing
temperatures = [25, 30, 35, 40, 45]

fahrenheit = [
    (c * 9/5) + 32
    for c in temperatures
]

print(fahrenheit)

# Example B: Missing or invalid values
data = [10, 20, None, 30, None, 40]

clean_data = [
    value
    for value in data
    if value is not None
]

print(clean_data)

# Example C: Feature transformation
ages = [18, 22, 35, 45, 60]

age_groups = [
    "Young" if age <= 22 else "Adult"
    for age in ages
]

print(age_groups)

# These are small examples of operations you will encounter in data preprocessing and feature engineering.
###################################################################################################

# 11. Practical Assignment
# Required for Lesson Completion
# Create and solve the following exercises in your file:

# 13_comprehensions.py

# Level 1 — Fundamentals

# 1. Generate squares of numbers from 1 to 20 using list comprehension.
numbers = range(1, 21)

squares = [x ** 2 for x in numbers]

print(squares)

# 2. Extract all odd numbers from 1 to 100.
numbers = range(1, 101)

odd_numbers = [x for x in numbers if x % 2 == 1]

print(odd_numbers)

# 3. Convert a list of names into uppercase.
names = ["Zeeshan", "JEELAni", "HaSnaIN", "mahir", "MOHID"]

uppercase_name = [name.upper() for name in names]

print(uppercase_name)

# 4. Extract words containing more than five characters.
words = ["Mahir", "Hasnain", "Jeelani", "Ali", "Zeeshan", "Saqib", "MD", "John"]

more_than_five_charactor_words = [x for x in words if len(x) > 5]

print(more_than_five_charactor_words)

# 5. Calculate cubes of numbers from 1 to 15.

numbers = range(1, 16)

cubes = [x ** 3 for x in numbers]

print(cubes)

# Level 2 — Intermediate

# 6. Separate passing marks (40 or above) from a list of student marks.

student_marks = [20, 30, 40, 50, 60]

passed = [x for x in student_marks if x >= 40]

print(passed)

# 7. Replace negative numbers with zero using if-else.
numbers = [1, 2, 4, 0, -1, -3, 9, 0, -5]

non_negative_list = [
    x if x >= 0 else 0
    for x in numbers
]

print(non_negative_list)

# 8. Create a dictionary mapping numbers from 1 to 10 to their cubes.
numbers = range(1, 11)

numbers_cube = {x: x ** 3 for x in numbers}

print(numbers_cube)

# 9. Remove duplicates from a list using set comprehension.

numbers = [1, 2, 3, 2, 1, 0, 4, 4, 5]

unique_values = {x for x in numbers}

print(unique_values)

# 10. Flatten a nested list using nested comprehension.

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flattened = [
    number
    for row in matrix
    for number in row
]

print(flattened)

# Level 3 — Data Science Applications

# 11. Remove None values from a dataset.
data = [10, 20, None, 30, None, 40, 50, None, 60]

clean_data = [
    value
    for value in data
    if value is not None
]

print(clean_data)

# 12. Convert Celsius temperatures into Fahrenheit.

temperatures = [25, 30, 35, 40, 50]

fahrenheit = [
    ( c * 9/5 ) + 32
    for c in temperatures
]

print(fahrenheit)

# 13. Extract salaries greater than ₹50,000.

salaries = [10000, 20000, 30000, 40000, 50000, 60000, 70000, 800000, 90000, 100000]

high_salaries = [
    salary
    for salary in salaries
    if salary > 50000
]

print(high_salaries)

# 14. Create a dictionary containing student names and their grades..

students = ["Zeeshan", "Jeelani", "Mahir", "Hasnain", "Mohid"]

grades = ["A", "B", "A+", "A+", "B+"]

student_grades = {
    name: grade
    for name, grade in zip(students, grades)
}

print(student_grades)

# 15. Normalize numerical values using min-max normalization.
# For exercise 15, use:
# xnormalized = x - xmin / xmax - xmin

numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# Find minimum and maximum values.
xmin = min(numbers)
xmax = max(numbers)

# Apply min-max normalization.
normalized_values = [
    (x - xmin) / (xmax - xmin)
    for x in numbers
]

print("Original values:", numbers)
print("Minimum values:", xmin)
print("Maximum values:", xmax)
print("Normalized Values:", normalized_values)