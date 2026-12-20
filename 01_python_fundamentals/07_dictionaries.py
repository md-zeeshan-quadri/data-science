# 1. What is a Dictionary?
# Ans. Python Dictionary is data structure which is store data in key-value Pairs.

student = {
    "name": "Zeeshan",
    "age": 20,
    "marks": 95.5,
    "is_passed": True
}

print(student)
# In Dictionary each key identify its own value.

# 2. Creating Dictionaries
# Empty Dictionary
student = {}

print(student)
print(type(student))

# String Keys
person = {
    "name": "MD Zeeshan",
    "city": "Patna"
}

print(person)

# Integer Keys
numbers = {
    1: "One",
    2: "Two",
    3: "Three"
}

print(numbers)

# Mixed Data Types
data = {
    "name": "MD Zeeshan",
    "age": 20,
    "marks": 95.5,
    "passed": True
}

print(data)

# 3. Accessing Dictionary Values
# We access values from keys not from index.
student = {
    "name": "MD Zeeshan",
    "age": 20,
    "marks": 95.5
}

print(student["name"])
# List -> Index se access
# Tuple -> Index se access
# Dictionary -> Key se access

# 4. get() Method
student = {
    "name": "MD Zeeshan",
    "age": 20
}

print(student.get("name"))
print(student.get("marks"))
print(student.get("marks", 0))
# get() ka advantages: Missing key par KeyError nahi deta.

# 5. Data Science Application
student = {
    "student_id": 101,
    "name": "MD ZEESHAN",
    "math_marks": 95,
    "science_marks": 94,
    "english_marks": 93
}

total = (
    student["math_marks"]
    + student["science_marks"]
    + student["english_marks"]
)

average = total / 3

print("Student:", student["name"])
print("Total Marks:", total)
print("Average:", average)

# 6. Removing Elements from Dictionaries
# 6.1 Removing an element using pop()
# pop() - Removes specific key-value pairs.
student = {
    "name": "Zeeshan",
    "age": 20,
    "marks": 95.5
}

removed = student.pop("age")
print("Removed:", removed)
print("Remaining:", student)
# Important: pop() removed value return bhi karta hai.

# 6.2 popitem()
# popitem() - Last inserted key-value pair remove karta hai.
student = {
    "name": "MD Zeeshan",
    "age": 20,
    "marks": 95.5
}

removed = student.popitem()

print("Removed: ", removed)
print("Remaining: ", student)

# 6.3 del
# del() - Specific key ya complete dictionary delete karta hai.
student = {
    "name": "Zeeshan",
    "age": 20,
    "marks": 99
}

del student["age"]

print(student)

# 6.4 clear()
# clear() - Dictionaries all elements will be removed.
student = {
    "name": "Zeeshan",
    "age": 20,
    "marks": 95.5
}

student.clear()
print(student)


# 7. Dictionary Methods:
student = {
    "name": "MD Zeeshan",
    "age": 20,
    "marks": 95.5
}

print(student.keys())
print(student.values())
print(student.items())

# 8. Adding & Updating Dictionary Elements
student = {
    "name": "Zeeshan",
    "age": 20
}

student["city"] = "Patna"
student["gender"] = "Male"
student["age"] = 21

print(student)

# 9. Dictionary Membership Operators - in and not in
student = {
    "name": "MD ZEESHAN",
    "age": 20,
    "marks": 95
}

print("name" in student)
print("city" in student)
print("city" not in student)
print("name" not in student)
print("MD ZEESHAN" in student.values())
print(20 in student.values())
print(20 in student)

# Values check karne ke liye:
# Data Science Practical Application
# Suppose I want to check that students email available or not in dataset.
student = {
    "name": "MD ZEESHAN",
    "age": 20,
    "marks": 95
}

if "email" in student:
    print("Email Available")
else:
    print("Email Missing")
# Real datasets mein missing fields check karne ke liye useful hai.

# 10. Dictionary Iteration(for loop)
student = {
    "name": "Zeeshan",
    "age": 20,
    "marks": 95.5
}

for key in student:
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key, ":", value)
# Data Science Application: Process multiple records in dataset.

# 11. Nested Dictionaries
# Concept: Jab ek dictionary ke andar doosri dictionary hoti hai, use nested dictionary kahte hain
students = {
    "student_1": {
        "name": "MD ZEESHAN",
        "age": 20,
        "marks": 95
    },
    "student_2": {
        "name": "GHULAM JEELANI",
        "age": 13,
        "marks": 98
    },
    "student_3": {
        "name": "MD MOHID",
        "age": 11,
        "marks": 97
    }
}

print(students)

# Accessing Nested Values
print(students["student_1"]["name"])
print(students["student_3"]["age"])
print(students["student_2"]["marks"])

# Iterating Nested Dictionaries
for student_id, details in students.items():
    print("Student ID:", student_id)

    for key, value in details.items():
        print(key, ":", value)

print("------------------------------------------")
# Data Science Application: Multiple students, customers, employees aur records ko structured format me store karna.

# 12. update() Method
# Concept: update() method dictionary me new key-value pairs add karta hai aur existing keys ki values update karta hai.
# Adding New Elements
student = {
    "name": "Zeeshan",
    "age": 20
}

student.update({
    "city": "Patna",
    "marks": 100
})

print(student)

# Updating Existing Elements
student = {
    "name": "Zeeshan",
    "age": 20,
    "marks": 90
}

student.update({
    "age": 21,
    "marks": 98
})

print(student)

# Adding and Updating Together
student = {
    "name": "MD ZEESHAN",
    "age": "20"
}

student.update({
    "age": 21,
    "city": "Patna",
    "marks": 95
})

print(student)
# Important: update() existing keys ko overwrite karta hai aur missing keys add karta hai.

# 13. Dictionary Comprehension
# Concept: Dictionary Comprehension ek short aur powerful technique hai jisme hum existing data se new dictionary create kar sakte hain
# Creating dictionary using comprehension

numbers = [1, 2, 3, 4, 5]

squares = {
    num: num ** 2
    for num in numbers
}

print(squares)

# Dictionary Comprehension with Numbers
numbers = [1, 2, 4, 5, 6, 7, 8, 9, 10]

even_numbers = {
    num: num ** 2
    for num in numbers
    if num % 2 == 0
}

print(even_numbers)

# Practical Data Science Example
student_marks = {
    "MD ZEESHAN": 49,
    "MD GHULAM JEELANI": 100,
    "MD MOHID": 85,
    "MD MAHIR": 90,
    "MD HASNAIN": 95
}

passed_students = {
    name: marks
    for name, marks in student_marks.items()
    if marks >= 50
}

print(passed_students)

# Data Science Application: Filtering data, transforming records aur selecting specific observations.

################################################################################################################################
################################################################################################################################
################################################################################################################################

# 14. setdefault() Method
# Concept: setdefault() kisi key ko check karta hai.
# Agar key already present hai, toh existing value return karta hai.
# Agar key missing hai, toh key ko default value ke saath add karta hai.

# Key Already Exists
student = {
    "name": "Zeeshan",
    "age": 20
}
result = student.setdefault("name", "Unknown")

print(result)
print(student)

# Key Does Not Exist
student = {
    "name": "Ghulam Jeelani",
    "age": 20
}

result = student.setdefault("city", "Patna")

print(result)
print(student)

# Practical Example
employee = {
    "name": "Zeeshan",
    "salary": 50000
}

employee.setdefault("department", "Data Science")
employee.setdefault("salary", 60000)

print(employee)

# Notice: Salary 50000 hi rha, kyon ki woh key pehle se present thi.


# Data Science Practical Skills
# Ab hum dictionary ko real-world data handling me use karnge.

# Practical 1. Student Records Management
# Objective: Multiple students ka data store, access, update aur calculate karna.
students = {
    "101": {
        "name": "Zeeshan",
        "math": 95,
        "science": 94,
        "english": 93
    },

    "102": {
        "name": "Jeelani",
        "math": 96,
        "science": 97,
        "english": 98
    },

    "103": {
        "name": "Mahir",
        "math": 97,
        "science": 98,
        "english": 96
    }
}

# Display Student Records
for student_id, details in students.items():
    total = (
        details["math"]
        + details["science"]
        + details["english"]
    )

    average = total / 3

    print("Student ID:", student_id)
    print("Name:", details["name"])
    print("Total Marks:", total)
    print("Average:", average)
    print("-------------------------")
# Skills learned: Nested dictionaries, iteration, calculations and accessing records.

# Practical 2. Frequency Counting
# Objective: Kisi list me har element kitni baar appear hua, ye calculate karna.
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]

frequency = {}

for num in numbers:

    frequency[num] = frequency.get(num, 0) + 1

print(frequency)

# Agar number dictionary me nhi hai, toh 0 milega.
# Agar already present hai, toh existing count milega.
# Har occurrence par count 1 increase hoga.

# Data Science Application: Frequncy distribution, categorical data analysis aur counting observations.

# Practical 3. Word Counting
# Objective: Kisi sentence ya paragraph me har word ki frequency count karna.
text = "python is powerful python is useful python is popular"

words = text.split()

word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

print(word_count)

# Bonus: Most Frequent Word
most_common = max(
    word_count,
    key = word_count.get
)

print("Most Frequent Word:", most_common)
print("Frequency:", word_count[most_common])

# Data Science Application: NLP, text analysis and document analytics.

# Practical 4. Product Inventory Management
# Objective: Products ka price aur stock manage karna.

inventory = {
    "laptop": {
        "price": 50000,
        "stock": 10
    },

    "mobile": {
        "price": 20000,
        "stock": 15
    },

    "keyboard": {
        "price": 1000,
        "stock": 25
    }
}

# Display Inventory
for product, details in inventory.items():
    print("Product:", product)
    print("Price:", details["price"])
    print("Stock:", details["stock"])
    print("-----------------------------------")

# Updating Stocks

inventory["laptop"]["stock"] -= 2
inventory["mobile"]["stock"] += 5
print(inventory)

# Calculate Total Inventory Value

total_value = 0

for product, details in inventory.items():

    value = details["price"] * details["stock"]

    total_value += value

    print("Total Inventory Value:", total_value)

# Data Science Application: Retail analytics, inventory analysis aur business intelligence.

# Practical 5. JSON-like Data Handling
# Important for Data Science

# Concept: JSON(JavaScript Object Notation) ek popular data format hai jo applications aur APIs ke beech data exchange karne me use hota hai.

# Python dictionaries aur JSON objects ka structure kaafi similar hota hai.


# JSON-like Data Structure
user = {
    "id": 101,
    "name": "Ghulam Jeelani",
    "age": 13,
    "skills": ["Python", "SQL", "Statistics"],
    "location": {
        "city": "Purnea",
        "State": "Bihar",
        "Country": "India"
    }
}

print(user)

# Accessing Nested Data
print(user["name"])
print(user["skills"][0])
print(user["location"]["city"])

# Updating JSON-like Data
user["age"] = 21
user["skills"].append("Machine Learning")
user["location"]["city"] = "Mankol"
print(user)

# Converting Dictionary into JSON
import json

json_data = json.dumps(user, indent=4)

print(json_data)

# Converting JSON into Dictionary
python_data = json.loads(json_data)

print(type(python_data))

print(python_data["name"])


# Data Science Application: APIs web data, configuration files aur structured data processing.