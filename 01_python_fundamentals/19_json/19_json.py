# # 1. What is JSON?
# # For example,suppose we want to store information about a student.

# {
#     "name": "Zeeshan",
#     "age": 20,
#     "course": "Data Science",
#     "skills": ["Python", "SQL", "Machine Learning"],
# #    "is_learning": true
# }

# # 2. JSON vs Python Dictionary
# # Python example,
# student = {
#     "name": "Zeeshan",
#     "age": 22,
#     "is_learning": True
# }


# # JSON representation
# {
#     "name": "Zeeshan",
#     "age": 22,
# #    "is_learning": true
# }


# # 4. Convert Python Dictionary into JSON.
# import json

# student = {
#     "name": "MD Zeeshan",
#     "age": 20,
#     "course": "Data Science"
# }

# data = json.dumps(student, indent = 4)

# print(data)
# # indent = 4 makes the JSON output readable.


# # 5. Convert JSON into Python Dictionary
# import json

# data = '{"name": "MD Zeeshan", "age": 20}'

# student = json.loads(data)

# print(student)
# print(student["name"])
# print(student["age"])


# # 6. Write JSON into a File
# import json

# student = {
#     "name": "MD ZEESHAN",
#     "age": 25,
#     "course": "Data Science"
# }

# with open("python_fundamentals/19_json/student.json", "w") as file:
#     json.dump(student, file, indent = 4)

# # This creates a student.json file and stores the data inside it.


# # 7. Read JSON from a File
# import json

# with open("python_fundamentals/19_json/student.json", "r") as file:
#     student = json.load(file)

# print(student)
# print(student["name"])
# print(student["age"])
# print(student["course"])

# # This reads the JSON file and converts its contents into a Python dictionary.

# 9. Mini Project: Student Record Manager
# Build a small application that can:
# 1. Add student information.
# 2. Save student information in a JSON file.
# 3. Read student records.
# 4. Display all student records.
# 5. Update student information.
# This project will combine your previous File Handling knowledge with JSON.