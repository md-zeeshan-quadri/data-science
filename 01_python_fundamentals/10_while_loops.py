# 1. Basic While Loop

count = 1

while count <= 5:
    print(count)
    count += 1


# 2. Infinite While Loop

count = 1

while count <= 5:
    print(count)


# 3. While Loop with User Input

password = ""

while password != "python123":
    password = input("Enter your password: ")

print("Access Granted!")

# 4. Sum of Numbers
number = 1
total = 0

while number <= 10:
    total += number
    number += 1

print("Total:", total)


# 5. Multiplication Table

number = 5
i = 1

while i <= 10:
    print(number, "x", i, "=", number * i)
    i += 1

number = 5
i = 1

while i <= 10:
    print(number)


number = 11
i = 11

while i <= 20:
    print(number, "x", i, "=", number * i)
    i += 1

# 6. Reverse Counting
number = 10

while number >= 1:
    print(number)
    number -= 1

print("Blast Off!")

# 7. break with while Loops
# Terminates the loop immediately.

i = 1

while i <= 10:
    if i == 5:
        break

    print(i)
    i += 1

# 8. Continue with while Loops
# continue: Skips the current iteration and moves to the next iteration.

i = 0

while i < 5:
    i += 1

    if i == 3:
        continue

    print(i)

# 9. Print 1-20(Level - Beginner)
i = 1

while i <= 20:
    print(i)
    i += 1

# 10. Print even numbers from 1-50 (Level - Begginner)

i = 2                   # Starts from the first even number.

while i <= 50:          # Stops at 50.
    if i % 2 == 0:
        print(i)
        i += 2          # Moves to the next even number.
