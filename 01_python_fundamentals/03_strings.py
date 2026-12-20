# Write your code below this line 👇
print("Hello world!")

print("\nHello world!")
print("Hello world!")

print("\nHello world!\nHello world!\nHello world!")

print("\nHello world!\nI am MD Zeeshan.\nI am currently living in milky way galaxy and you?")

print("Hello" + " " + "Zeeshan")
print("Hello " + "Zeeshan")
print("Hello" + " Zeeshan")

# 1. String Indexing and Slicing
# Indexing: Access any particular character from string.
name = "Zeeshan"
print(name[0])
print(name[1])
print(name[-1])

# Slicing: Extract a particular portion of a string.
name = "Zeeshan"
print(name[0:3])
print(name[2:5])
print(name[:4])
print(name[2:])

# 2. Sting Methods
name = "zeeshan"
print(name.upper())
print(name.lower())
print(name.strip())
print(name.replace("z", "J"))

# 3. Split() and join()
# split(): This convert's string into list
text = "I love Data Science"
words = text.split()
print(words)

# join(): Ye list ke strings ko ek string me combine karta hai.
words = ["I", "love", "Python"]
result = " ".join(words)
print(result)

# 4. String Formatting(F-strings)
name = "Zeeshan"
age = 22

print(f"My name is {name} and I am {age} years old.")

# 5. Escape Characters
# Special characters ko represent karne ke liye use hote hain.
# \n   #New line
# \t   #Tab space
# \\   # Backslash

print("Hello\nWorld")
print("Hello\tWorld")
print("C:\\Users\\Zeeshan")

# 1. New Line Escape Sequence
# Learn to use `\n` to add a new line to strings.
print("Hello")
print("World")

# is the same as:
print("Hello\nWorld")

# 2. String Concatenation
# Use the plus symbol `+` to concatenate different strings together

print("My name is" + " " + "Angela")
# will output: "My name is Angela"
