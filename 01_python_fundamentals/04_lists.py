# Random Module

import random

random_integer = random.randint(1, 10)
print(random_integer)

random_number_0_to_1 = random.random() * 10
print(random_number_0_to_1)

random_float = random.uniform(1, 10)
print(random_float)

random_heads_or_tails = random.randint(0, 1)
if random_heads_or_tails == 0:
    print("Heads")
else:
    print("Tails")


# Lists

# 1. append and extend method
fruits = ["Apple", "Banana", "Guava", "Grapes", "Orange"]
print(fruits)

fruits.append("Apple")
fruits.extend(["Apple", "Pineapple", "Papaya", "Watermelon"])

print(fruits)

# 2. Positive and negative indexing
fruits = ["Apple", "Banana", "Guava", "Orange"]
print(fruits[0])
print(fruits[2])
print(fruits[-1])
print(fruits[-2])
# 3. insert()
fruits = ["Apple", "Banana", "Orange"]
fruits.insert(1, "Mango")
print(fruits)

# 4. remove()
fruits = ["Apple", "Banana", "Guava"]
fruits.remove("Banana")
print(fruits)

# 5. pop()
fruits = ["Apple", "Banana", "Guava"]
fruits.pop(1)
print(fruits)

# 6. List Slicing
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::-1])

# 7. sort() and reverse()
numbers = [50, 10, 40, 20, 30]

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)

numbers.sort(reverse=True)
print(numbers)

# 8. in Operator
fruits = ["Apple", "Banana", "Mango"]

print("Apple" in fruits)
print("Orange" in fruits)

# 9. Looping Through Lists
animals = ["Goat", "Cow", "Horse", "Elephant", "Lion"]
for animal in animals:
    print(animal)

# 10. List Comprehension
numbers = [1, 2, 3, 4, 5]
squares = [x**2 for x in numbers]
print(squares)

# 11. count()
numbers = [10, 20, 10, 30, 10]
print(numbers.count(10))

# 12. index()
fruits = ["Apple", "Banana", "Mango"]
print(fruits.index("Mango"))
