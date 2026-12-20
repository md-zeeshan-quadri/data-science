##################### Exception Handling #####################

# # 1. Example:
# number = 10

# result = number / 0

# print(result)

try:
    number = 10
    result = number / 0
    print(result)

except ZeroDivisionError:
    print("You cannot divide by zero.")

# The program handles the error instead of crashing.

# 3. The five important components
# Python provides five important components for exception handling.

# A. try
# The try block contains code that might produce an exception.
# try:
    result = 100 / 5
    print(result)

# B. except
# The except block handles an exception if one occurs.
try:
    result = 100 / 0

except ZeroDivisionError:
    print("Division by zero is not  allowed.")

# C. Multiple except Blocks
# You can handle different types of exeptions separately.

try:
    number = (int(input("Enter a number: ")))

    result = 100 / number

    print(result)

except ValueError:
    print("Please enter a valid integer.")

except ZeroDivisionError:
    print("Number cannot be zero.")

# D. else
# The else block executes only when no exception occurs in the try block.
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(result)

except ZeroDivisionError:
    print("An error occured.")

else:
    print("Calculation successful:", result)

# E. finally
# The finally block executes whether an exception occures or not.
try:
    file = open("data.text", "r")
    content = file.read()

except FileNotFoundError:
    print("File not found.")

finally:
    print("Execution completed.")

# 4. Common Python Exceptions
# Example:
data = [10, 20, 30]

try:
    print(data[10])

except IndexError:
    print("Index doesn't exist.")

# 5. Handling Multiple Exceptions Together
# Python allows you to handle multiple exceptions in one except block.

try:
    number = int("hello")
    result = 100 / number

except (ValueError, ZeroDivisionError, TypeError) as error:
    print("Error occured: ", error)

# Here, as error stores the exception object so you can inspect its message.

# 6. Raising Exceptions Using raise
# Some times you want to generate an exception intentionally when invalid input is received.

def calculate_average(marks):

    if len(marks) == 0:
        raise ValueError("Marks cannot be empty.")

    return sum(marks) / len(marks)

print(calculate_average([80, 90, 70]))

print(calculate_average([]))

# This is specially useful when validating datasets before performing calculations.

# 7. Creating Custom Exceptions
# Professinal Python applications sometimes require custom exceptions that describe specific business or application error.
# Example:
class InvalidAgeError(Exception):
    pass

def validate_age(age):

    if age < 0:
        raise InvalidAgeError("Age cannot be negative.")

    return "Age is valid."

try:
    print(validate_age(-3))

except InvalidAgeError as error:
    print(error)
# You can create your own exception classes by inheriting from Python's Exception class.


# 8. Real-World Data Science Applications

customers = [
    {"name": "Zeeshan", "age": 20},
    {"name": "Jeelani", "age": 13},
    {"name": "Mohid", "age": "unknown"},
    {"name": "Mahir", "age": 8}
]

valid_customers = []
invalid_customers = []

for customer in customers:

    try:
        age = int(customer["age"])

        if age < 0:
            raise ValueError ("Age cannot be negative.")

        valid_customers.append(customer)

    except (ValueError, TypeError) as error:
        invalid_customers.append({
        "customer": customer,
        "reason": str(error)
    })

print("Invalid customers: ", invalid_customers)
print("Valid customers: ", valid_customers)

# This is simplified example of data validation used in real-world data pipelines.

# Industry applications:
# You will eventually apply these concepts when working with pandas, APIs, databases, machine learing pipelines, and production data systems.


# 10. Practical Exercises
# Your turn — active learning
# Complete these exercises without looking at the solutions.

# Exercise 1 — Basic Exception Handling

# Create a program that divides two numbers and handles ZeroDivisionError.

try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    result = num1 / num2

    print("Division Result:", result)

except ZeroDivisionError:
    print("Error: You cannot divide a number by zero.")

except ValueError:
    print("Error: Please enter valid numerical values.")

else:
    print("Division completed successfully.")

finally:
    print("Program execution completed.")


# Understand:

# try -> Executes potentially risky code.
# except ZeroDivisionError -> Handles division by zero.
# except ValueError -> Handles invalid numerical input
# else -> Executes when no exception occurs
# finally -> Always executes


# Exercise 2 — Input Validation

# Ask the user for their age. Handle invalid numerical input using ValueError.

try:
    age = int(input("Enter your age: "))

    if age < 0:
        raise ValueError("Please enter a valid numeraical values.")

except ValueError:
    print("Please enter a valid age.")

else:
    print("Age is valid.")

finally:
    print("Program executes successfully.")


# Exercise 3 — List Processing

# Create a list of 5 numbers. Safely handle an invalid index using IndexError.

numbers = [10, 20, 30, 40, 50]

try:
    print("Selected numbers:", numbers[3])

except IndexError:
    print("Please enter a correct index.")

else:
    print("Program executed successfully.")

finally:
    print("Program finished.")


# Exercise 4 — Dictionary Processing

# Create a student dictionary and handle a missing key using KeyError.

students = [
    {"name": "Zeeshan", "age": 20},
    {"name": "Jeelani", "age": 13},
    {"name": "Mohid"},
    {"name": "Mahir", "age": 8}
]

valid_students = []
invalid_students = []

for student in students:

    try:
        age = int(student["age"])

        if age < 0:
            raise ValueError ("Age cannot be negative.")

        valid_students.append(student)

    except KeyError as error:
        invalid_students.append({
            "students": student,
            "reason": str(error)
        })

print("Invalid students:", invalid_students)
print("Valid students:", valid_students)


# Exercise 5 — File Handling

# Open a CSV file and handle FileNotFoundError if it does not exist.
# Topic: File Handling + Exception Handling
# Objective: Open a CSV file and handle FileNotFoundError if it does not exist.

try:
    file = open("student.csv", "r")

    content = file.read()

    print("File content:")

    print(content)

    file.close()

except FileNotFoundError:
    print("Error: student.csv was not found")

finally:
    print("File handling process completed.")


# Exercise 6 — Data Science Challenge
# Data Science Validator
# Build a dataset validator that separates valid and invalid records, handles incorrect ages, and reports why records were rejected.

students = [
    {"name": "Zeeshan", "age": 20},
    {"name": "Jeelani", "age": 13},
    {"name": "Mohid", "age": "unknown"},
    {"name": "Mahir", "age": 8},
    {"name": "Ali"},
    {"name": "Ahmed", "age": -5},
    {"name": "Sara", "age": "25"},
    {"name": "Ayesha", "age": 22}
]

valid_students = []
invalid_students = []

for student in students:

    try:
        # Check whether name exists
        name = student["name"]

        # Check whether age exists and convert it
        age = int(student["age"])

        # Validate age
        if age < 0:
            raise ValueError("Age cannot be negative.")

        # Add valid student
        valid_students.append({
            "name": name,
            "age": age
        })

    except KeyError as error:

        invalid_students.append({
            "student": student,
            "reason": f"Missing key: {error}"
        })

    except ValueError as error:

        invalid_students.append({
            "student": student,
            "reason": str(error)
        })

    except TypeError as error:

        invalid_students.append({
            "student": student,
            "reason": str(error)
        })


# Display results

print("\n========== DATASET VALIDATION REPORT ==========")

print("\nVALID STUDENTS:")

for student in valid_students:
    print(student)

print("\nINVALID STUDENTS:")

for student in invalid_students:
    print(student)

print("\n========== SUMMARY ==========")

print("Total students:", len(students))
print("Valid students:", len(valid_students))
print("Invalid students:", len(invalid_students))

print("\nDataset validation completed successfully.")


# 11. 5-question assessment
# Beginner → Intermediate

# 1. Which block handles an exception?
# Answer: except

# 2. Which block executes when no exception occurs?
# Answer: else

# 3. Which exception occurs when converting 'hello' to an integer?
# Answer: ValueError

# 4. Which keyword intentionally raises an exception?
# Answer: raise

# 5. Which class should a custom exception normally inherit from?
# Answer: Exception