# for Loops


fruits = ["Apple", "Peach", "Pear"]
for fruit in fruits:
    print(fruit)
    print(fruit + "pie")

print(fruits)


# Highest Score
student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]

total_student_scores = sum(student_scores)
print(total_student_scores)

sum = 0
for score in student_scores:
   sum += score

print(sum)

print(max(student_scores))

for score in student_scores:
    print(score)



student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]

max_score = 0
for score in student_scores:
    if score > max_score:
        max_score = score

print(max_score)



# for Loops With Range

# 1. Doesn't do anything
print(range(1, 10))

# 2. Prints 1 to 9
for number in range(1, 10):
    print(number)

# 3. Prints 1 to 10
for number in range(1, 11):
    print(number)

# 4. Gauss challenge
total = 0
for number in range(1, 101):
    total += number
print(total)

# 5. range() with Step
for i in range(2, 11, 2):
   print(i)

# 6. Looping Through Strings
name = "Zeeshan"
for letter in name:
    print(letter)

# 7. enumerate()
fruits = ["Apple", "Banana", "Mango"]
for index, fruit in enumerate(fruits):
    print(index, fruit)

# 8. Nested For Loops
for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)

# 9. Calculating Average using For Loop
marks = [80, 90, 70, 85, 95]
total = 0

for mark in marks:
    total += mark

average = total / len(marks)

print("Average: ", average)

# 10. break
for i in range(1, 11):
    if i == 5:
        break
    print(i)

# 11. continue
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

# 12. zip() with For Loop
names = ["Ali", "Ahmed", "John"]
marks = [80, 90, 85]

for name, mark in zip(names, marks):
    print(name, mark)

# 13. else with for loop
for number in range(1, 6):
    print(number)
else:
    print("Loop completed!")

# 14. range() with Negative Step
for number in range(10, 0, -1):
    print(number)

# 15. enumerate() with Custom Start
fruits = ["Apple", "Banana", "Mango"]
for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)

# 16. Nested For Loops Practice
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


# 17. sum()
student_scores = [70, 80, 90]

total = sum(student_scores)
print(total)

# 18. max()
student_scores = [75, 85, 95]

highest_score = max(student_scores)
print(highest_score)

# 19. min()
student_scores = [72, 74, 76]

lowest_score = min(student_scores)
print(lowest_score)

# 20. len()
student_scores = [80, 85, 90]

total_students = len(student_scores)
print(total_students)

# 21. For Loop se Maximum Find Karna
student_scores = [75, 85, 95]

max_score = 0

for score in student_scores:
    if score > max_score:
        max_score = score
print(max_score)