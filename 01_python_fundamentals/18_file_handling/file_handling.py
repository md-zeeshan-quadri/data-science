# 4. Reading a File
# First, create a file named data.txt:


# Now read it:
file = open("data.txt", "r")

content = file.read()

print("\nMy brief introduction:-\n")

print(content)

file.close()

# 5. Writing to a File
file = open("data.txt", "w")

file.write("I am from Milkyway galaxy.")

file.close()

# 6. Appending to a file
# Append adds new content without deleting existing content.
file = open("data.txt", "a")

file.write("\nI am passionate about my goal.")

file.close()

# Count total lines
with open("data.txt", "r") as file:
    lines = file.readlines()

print("Total lines: ", len(lines))


# 7. The with Statement(Very Important)
# Professional python code generally uses with to manage files.
with open("data.txt", "r") as file:
    content = file.read()
    print(content)

# Advantages:
# Automatically close the file.
# Cleaner code.
# Safer resource management.

# 8. Reading Line by Line
with open("data.txt", "r") as file:
    for line in file:
        print(line.strip())

# Strip() removes unnecessary whitespace and newline characters from the beginning and end.

# 9. Exception Handling with File Handling
# What happens if the file doesn't exist?
try:
    with open("unknown.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("File does not exist!")

# This prevents your program from crashing due to this missing-file error.


# 10. Practical Project - Student Record Manager
# Build a program that can save and display student records.
def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    marks = input("Enter student marks: ")

    with open("students.txt", "a") as file:
        file.write(f"{name}, {age}, {marks}\n")

    print("Student record saved!")


def show_students():
    try:
        with open("students.txt", "r") as file:
            print(file.read())

    except FileNotFoundError:
        print("No student records found!")


add_student()
show_students()