# 1. Calculate the average of three numbers

# Example: Without a function
a = 10
b = 20
c = 30

average = (a+b+c) / 3

print(average)

# Example: With a function

def calculate_average(a, b, c):
    average = (a+b+c) / 3
    print(average)

calculate_average(2, 3, 4)
calculate_average(5, 6, 7)
calculate_average(7, 6, 8)

# 2. Function Syntax
# Example: 
def multiply(a, b):
    result = a * b
    return result

answer = multiply(5, 4)

print(answer)

# 3. Defining and Calling Functions
# There are two different operations.
# A. Defining a function

def greet():
    print("Welcome to Data Science!")

# Defining a function does not execute its code.

# B. Calling a function
greet()

# A function can be called multiple times:
greet()
greet()
greet()

# Remember: A function must be defined before it is called during normal sequential execution.

# 4. Parameters and Arguments
# These two terms are extremely important.
# Parameters: A variable written inside the function defination.
# Argument: An actual value passed when calling the function.
# Example:
def calculate_square(number):
    return number ** 2

result = calculate_square(5)

print(result)

# number is the parameter.
# 5 is the Argument.
# 25 is the returned result.


# Types of arguments
# A. Positional Arguments
# Values are assigned according to their position.
def student_info(name, age):
    print(name)
    print(age)

student_info("Alex", 22)

# B. Keyword Arguments
# Values are assigned using parameter names
def student_info(name, age):
    print(name)
    print(age)

student_info(age = 22, name = "Alex")

# C. Default Arguments
# A parameter can have a default value.
def calculate_discount(price, discount = 10):
    final_price = price - (price * discount / 100)
    return final_price

print(calculate_discount(1000))
print(calculate_discount(1000, 20))

# If you don't provide a discount, python uses 10%.

# 5. The Difference Between print() and return
# Very Important Concept
# Many beginners confuse these two.

# Using print():
def calculate_sum(a, b):
    print(a + b)

result = calculate_sum(10, 20)

print(result)

# Why?
# Because print() displays a value but does not return it. A function without an explicit return statement returns None.

# Using return
def calculate_sum(a, b):
    return a + b

result = calculate_sum(30, 40)

print(result)

# Why is return important in Data Science?
# Because we frequently need to pass calculated results from one operation to another.
# Example:
def calculate_average(numbers):
    return sum(numbers) / len(numbers)

data = [10, 20, 30, 40, 50]

average = calculate_average(data)

print(average)

# The returned result can how be reused in further calculations.

# 6. Multiple Parameters and Multiple Return Values
# A funtion can accept multiple inputs and return multiple outputs.
def analyze_data(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    minimum = min(numbers)
    maximum = max(numbers)

    return total, average, minimum, maximum

data = [10, 20, 30, 40, 50]

total, average, minimum, maximum = analyze_data(data)

print("Total: ", total)
print("Average: ", average)
print("Minimum: ", minimum)
print("Maximum: ", maximum)

# Data Science Application: One function can calculate multiple descriptive statistics from a dataset.

# 7. Variable Scope: Local and Global Variables
# Scope determines where a variable can be accessed.

# A. Local Variables
# A variable created inside a function is generally accessible only inside that function.
def calculate():
    result = 100
    print(result)

calculate()
# print(result)    # NameError

# B. Global Variables
# A variable defined outside a function can generally be accessed inside it.
dataset_name = "Student Performance"

def display_dataset():
    print(dataset_name)

display_dataset()

# Professional recommendation:
# Prefer passing data through function parameters and returning results rather then modifying global variables.

# 8. *args and **kwargs
# These are useful when we don't know in advance how many arguments a function will receive.

# A. Allows a function to accept multiple positional arguments.
def calculate_total(*numbers):
    total = sum(numbers)
    return total

print(calculate_total(10, 20, 30))
print(calculate_total(5, 10, 15, 20))

# B. **kwargs
# Allows a function to accept multiple keyword arguments.
def student_details(**details):
    for key, value in details.items():
        print(key, ":", value)

student_details(
    name = "Alex",
    age = 22,
    score = 95
)
# These techniques are useful when designing flexible data-processing functions and working with Python libraries.

# 9. Lambda Functions
# A lambda function is a small anonymous function that can contain a single expression.
# Normal function:
def square(number):
    return number ** 2

# Equivalent lambda function:
square = lambda number: number ** 2
print(square(5))

# Data Science Example
students = [("Alex", 85), ("John", 70), ("David", 95)]

students.sort(key=lambda student: student[1])

print(students)
# This sorts students according to theire scores.

# 10. Functions with Data Science Applications
# Now let's combine what we have learned.

# Imagine that you have collected student marks and need to analyze them.

def analyze_student_scores(scores):
    total = sum(scores)
    average = total / len(scores)
    highest = max(scores)
    lowest = min(scores)
    passed = sum(1 for score in scores if score >= 40)
    failed = len(scores) - passed

    return {
        "total": total,
        "average": average,
        "highest": highest,
        "lowest": lowest,
        "passed": passed,
        "failed": failed
    }

student_scores = [85, 90, 35, 70, 25, 95, 60]

results = analyze_student_scores(student_scores)

for key, value in results.items():
    print(key, ":", value)

# This is a small example of how functions help us build reusable data analysis pipelines.

###################################################################################################

# 11. Additional Professional Concepts
# These concepts are also important for Data Science:
# Concept	Priority	Application
# Docstrings	Essential	Documenting functions
# Type Hints	Essential	Making expected input/output clear
# Input Validation	Essential	Preventing invalid data
# Error Handling in Functions	Essential	Handling problematic data
# Pure Functions	Essential	Predictable data transformations
# Recursive Functions	Basic awareness	Understanding recursion
# Nested Functions	Basic awareness	Function inside another function
# Higher-Order Functions	Essential	Working with functions as inputs
# map() and filter()	Essential	Transforming and filtering data
# List Comprehensions	Already introduced	Efficient data transformations

# We will study these in practical detail rather than merely memorizing definitions.

###################################################################################################

# 12. Your Practice Exercises
# Hands-on Practice
# Solve these exercises yourself. Don't immediately look for solutions.

# Level 1 — Basic
# Create a function that accepts two numbers and returns their sum.
# Create a function that checks whether a number is even or odd.
# Create a function that calculates the square and cube of a number.
# Create a function that accepts a name and prints a welcome message.
# Create a function that calculates the average of a list of numbers.

# Level 2 — Intermediate
# Create a function that accepts a list and returns its maximum and minimum values.
# Create a function that counts positive, negative and zero values in a list.
# Create a function that removes duplicate elements from a list.
# Create a function that accepts student marks and calculates their average, highest and lowest marks.
# Create a function that returns the number of missing values represented by None in a list.

# Level 3 — Data Science Focus

# Create a function that normalizes numerical data using Min-Max normalization.

# Formula:

# Xnormalized = X - Xmin / Xmax - Xmin

# Create a function that calculates the median of a numerical list.
# Create a function that identifies outliers using the IQR method.
# Create a function that replaces missing values with the mean of the available values.
# Create a reusable function that generates a statistical summary containing count, mean, minimum, maximum and range.

###################################################################################################