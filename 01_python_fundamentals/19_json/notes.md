1. What is JSON?
JSON (JavaScript Object Notation) is a lightweight data format used to store and exchange data between applications.

JSON is widely used in:
- APIs
- Data exchange between applications
- Web development
- Machine Learning applications
- Configuration files
- Data storage

2. JSON vs Python Dictionary
They look similar, but they are not exactly the same.
Python	JSON
dict	Object
True	true
False	false
None	null
Single or double quotes	Double quotes only


3. Python JSON Module
Python provides a built-in module called json.

You don't need to install anything.
import json

Four important methods:
Method	Purpose
json.dumps()	Python object → JSON string
json.loads()	JSON string → Python object
json.dump()	Write JSON into a file
json.load()	Read JSON from a file



Question: Why do we use json.dumps() instead of simply printing a Python dictionary?
Answer: We use json.dumps() because it converts a Python dictionary into a valid JSON-formatted string, which can be easily shared with other applications, APIs, and systems.

Example
1. Simply printing a Python dictionary:

student = {
    "name": "Zeeshan",
    "age": 20
}

print(student)

Output:

{'name': 'Zeeshan', 'age': 20}
Notice:

Uses single quotes.

This is Python dictionary representation, not valid JSON.

2. Using json.dumps():

import json

student = {
    "name": "Zeeshan",
    "age": 20
}

print(json.dumps(student))

Output:

{"name": "Zeeshan", "age": 20}

Now it's a valid JSON string.

Why is this important?
APIs: Exchange data between applications.

Data storage: Store structured data in JSON format.

Compatibility: Other programming languages can understand JSON.

Data transfer: Send information between different systems.

💡 For Data Science, APIs and Agentic AI, JSON is especially important because applications and AI agents frequently exchange structured data in JSON format.


