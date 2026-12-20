# 4. Your first API request in Python
import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)

print(response.status_code)
print(response.json())

# Understand these lines:
# import requests: Imports the library.
# requests.get(): Sends a GET request.
# response.status_code: Returns the HTTP status code.
# response.json(): Converts JSON response data into Python objects.


# 3. HTTP Methods
# Method	Purpose

# GET       Retrieve data -> API se data retrieve kro.
# POST	    Create data -> API par new data send karo.
# PUT   	Update data -> Existing data update karo.
# PATCH 	Partially update data -> Existing data ka ek field update karo.
# DELETE	Delete data -> Existing data delete karo.


# 3.1. GET    Retrieve data -> API se data retrieve kro.

# API Practice Code:
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

data = response.json()

print("Status:", response.status_code)
print("Title:", data["title"])
print("User ID:", data["userId"])

# Your target: Understand how python communicates with external applications and retrieves with external applications and retrieve data through APIs.


# 3.2. POST	    Create data -> API par new data send karo.
import requests

url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "name": "MD ZEESHAN",
    "course": "Data Science"
}

response = requests.post(url, json = data)

print(response.status_code)
print(response.json())


# 3.3. PUT   	Update data -> Existing data update karo.
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

data = {
    "name": "Ghulam Jeelani",
    "course": "Hifz-e-Quran"
}

response = requests.put(url, json = data)

print(response.status_code)
print(response.json())

# 3.4. PATCH 	Partially update data -> Existing data ka ek field update karo.
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

data = {
    "name": "MD ZEESHAN"
}

response = requests.patch(url, json = data)

print(response.status_code)
print(response.json())

# 5. DELETE	Delete data -> Existing data delete karo.

import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.delete(url)

print(response.status_code)
print(response.json())

# JSONPlaceholder is a mock API. Its successful DELETE response doesn't mean a permanent database record was deleted.