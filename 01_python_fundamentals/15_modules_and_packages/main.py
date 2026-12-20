# File 2: main.py

import calculator

result = calculator.add(3, 4)

print(result)

print(calculator.multiply(5, 6))
print(calculator.add(9, 8))
print(calculator.multiply(15, 19))
###################################################################################################

# Task 6: Practice module aliases.

import calculator as calc

result = calc.add(3, 4)

print(result)

print(calc.multiply(5, 6))

print(calc.add(9, 8))

print(calc.multiply(15, 19))

# Meaning:
# calculator = Original module name.
# as = Alias banane ke liye keyword.
# calc = Module ka alternative/short name.
###################################################################################################

import data_utils

dataset = [12, 25, 36, 48, 55, 67, 89]

print("Mean: ", data_utils.calculate_mean(dataset))
print("Maximum: ", data_utils.find_max(dataset))
print("Minimum: ", data_utils.find_min(dataset))
print("Range: ", data_utils.calculate_range(dataset))

# Your objective: understand how reusable modules make data science projects easier to maintain.