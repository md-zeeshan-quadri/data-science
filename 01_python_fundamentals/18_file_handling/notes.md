1. What is File Handling?
Imagine you create a Python program that collects student information.

Without file handling:
- Data exists only while the program is running.
- When the program stops, the data may be lost.
With file handling:
- Data can be saved permanently in files.
- You can access it later.
- You can update or delete stored information.
2. Types of File Operations
Operation	Purpose
open()	Open a file
read()	Read file contents
write()	Write content
close()	Close a file
readline()	Read one line
readlines()	Read all lines into a list

3. Opening a File
Python uses the open() function.

Syntax:
file = open("data.txt", "r")

Here:
- data.txt = filename
- "r" = reading mode
File opening modes
Mode	Meaning
r	Read
w	Write (overwrites existing content)
a	Append (adds content)
x	Create a new file
rb	Read binary
wb	Write binary