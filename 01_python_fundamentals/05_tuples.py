# Creating Tuples

# Syntax
my_tuple = (10, 20, 30, 40)
print(my_tuple)

# 1. Integer Tuple
numbers = (10, 20, 30, 40, 50)
print(numbers)

# 2.String Tuple
fruits = ("Apple", "Banana", "Orange")
print(fruits)

# 3. Mixed Data Types
student = ("Zeeshan", 20, 100, True)
print(student)

# 4. Duplicate Elements
numbers = (10, 20, 10, 30, 20)
print(numbers)

# 5. Empty Tuple
empty_tuple = ()
print(empty_tuple)
print(type(empty_tuple))

# 6. Single Element Tuple
number = (10,)
print(number)
print(type(number))

# 7. Not a tuple
number = (10)
print(number)
print(type(number))

# 8. Tuple vs List
my_list = [10, 20, 30]
my_tuple = (10, 20, 30)

my_list[0] = 100
print(my_list)

# my_tuple[0] = 100   # TypeError
print(my_tuple)


# 9. Indexing
fruits = ("Apple", "Banana", "Orange", "Mango")

print(fruits[0])
print(fruits[1])
print(fruits[2])
print(fruits[3])
print(fruits[-1])
print(fruits[-2])
print(fruits[-3])
print(fruits[-4])


# 10. Slicing
numbers = (10, 20, 30, 40, 50, 60)

print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::2])
print(numbers[::-1])


# 11. Nested Tuples
students = (
    ("Jeelani", 85),
    ("Mohid", 90),
    ("Zeeshan", 95)
)

print(students[0])
print(students[1])
print(students[2])

# Access nested elements:
print(students[0][0])
print(students[0][1])

# 12. Data Science Application
student_data = (
    ("Jeelani", 85, 85),
    ("Mahir", 90, 93),
    ("Zeeshan", 95, 98)
)

for student in student_data:
    name = student[0]
    maths = student[1]
    science = student[2]

    print(name, maths, science)


# 13. Touple unpacking
student = ("Zeeshan", 20, 95)

name, age, marks = student

print(name)
print(age)
print(marks)

# 14. Tuple methods

numbers = (10, 20, 10, 30, 10)

print(numbers.count(10))
print(numbers.index(20))

# 15. Tuple concatenation

a = (10, 20)
b = (30, 40)

result = a + b
print(result)

# 16. Tuple repetition

numbers = (10, 20)
print(numbers * 3)

# 17. Tuple conversion
my_list = [10, 20, 30]

my_touple = tuple(my_list)

print(my_touple)
print(type(my_tuple))


# 18. Actual use of tuple in data science

def calculate_statistics(numbers):
    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers)

    return minimum, maximum, average

data = [10, 20, 30, 40, 50]

result = calculate_statistics(data)
print(result)