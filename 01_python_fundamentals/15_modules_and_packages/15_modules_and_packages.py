# 2. What is a module?
# A module is simply a Python file(.py) containing reusable Python code.
# Example:

# calculator.py

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def division(a, b):
    return a / b

# This file is a module named calculator.
# You can reuse its functions in another Python file.
 

# 3. Importing a module
# Create two files in your project.
# 3.1. calculator.py
# 3.2. main.py

# 4. Different ways to import

# Method 1 - Import the entire module
import math

print(math.sqrt(25))
print(math.pi)


# Method 2 - Import a specific function
from math import sqrt

print(sqrt(25))

# Method 3 - Import with a alias
import numpy as np

# Commonly used in Data Science


# Method 4 - Import multiple functions
from math import sqrt, factorial, pi

print(sqrt(49))
print(factorial(5))
print(pi)

# Avoid from module import * in professional projects because it can create naming conflicts and make code harder to undarstand.

# 5. Build-in Python modules
# Python comes with many useful modules.

# Module -> Purpose

# math -> Mathematical operations
# random -> Random numbers
# datetime -> Dates and time
# os -> Operating system operations
# sys -> Python interpreter information
# json -> JSON data processing
# statistics -> Statistical calculations
# collections -> Specialized data structures

# Example:
import random
import statistics
import datetime

numbers = [10, 20, 30, 40, 50]

print(random.randint(1, 100))
print(statistics.mean(numbers))
print(datetime.datetime.now())

# Data Science connection: You'll frequently use imports such as NumPy, Pandas, Matplotlib, and Scikit-learn.

# 7. Understanding __name__ and  __main__
# This is important for professional Python development.
def main():
    print("Python program started.")

if __name__ == "__main__":
    main()

# Explanation:
# When you execute a Python file directly, __name__ becomes "__main__".
# When another file imports it, __name__ is nornally the module's name.

# This helps prevent code from executing unintentionally when a module is imported.

# 8. Your practical implementation

# Task 1: Import the math module and calculate square roots.

import math

number1 = 25
number2 = 64
number3 = 144

print(math.sqrt(number1))
print(math.sqrt(number2))
print(math.sqrt(number3))

print(math.sqrt(121))

print(math.pi)
print(math.factorial(5))
print(math.pow(2, 3))

# Task 2: Import random and generate 10 random numbers.
import random

for i in range(10):
    number = random.randint(1, 100)
    print(number)


# Task 3: Use statistics to calculate mean, median and mode.
import statistics

data = [10, 20, 20, 30, 40, 50, 20]

mean = statistics.mean(data)
median = statistics.median(data)
mode = statistics.mode(data)

print("Mean: ", mean)
print("Median: ", median)
print("Mode: ", mode)

# Data Science connection: These three statistical measures are fundamental to Exploratory Data Analysis(EDA).


# Task 4: Create your own module named calculator.py.
# Completed in calculator.py and main.py.


# Task 5: Import your calculator module into another file.
# Completed in calculator.py and main.py.


# Task 6: Practice module aliases.
# Completed in calculator.py and main.py.

# Task 7: Implement if __name__ == "__main__":.


# Task 8: Create a package containing two modules and import them.


# 9. Data Science challenge
# Practical challenge
# Build a small reusable Data Science utility module.

# Create two files:

# File: data_utils.py, main.py