### Python Core Concepts Cheat Sheet

#This guide covers the fundamental building blocks of Python, using clean syntax and practical examples.

### 1. DATA TYPES & VARIABLES
#Variables are containers for storing data values. Python is dynamically typed, so you don't need to declare the type explicitly.

# Strings, Integers, Floats, and Booleans
name = "Gemini"          # String
version = 3              # Integer
accuracy = 0.99          # Float
is_active = True         # Boolean

# Type checking
print(f"Type of name: {type(name)}")

### 2. OPERATORS (Arithmetic & Logical)
#Used to perform operations on variables and values.

x = 10
y = 3

# Arithmetic
addition = x + y         # 13
power = x ** y          # 10 to the power of 3 = 1000
modulus = x % y         # Remainder of 10/3 = 1

# Logical
# 'and', 'or', 'not' are used instead of &&, ||, !
can_proceed = (x > 5) and (y < 5)  # True

### 3. CONDITIONALS (If, Elif, Else)
#Used for decision-making based on specific conditions.

score = 85

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
else:
    print("Grade: C")


### 4. LOOPS (For & While)
#Used to iterate over a sequence or repeat a block of code.

# For loop (Iterating over a range)
for i in range(3):
    print(f"Iteration: {i}")

# While loop (Based on a condition)
count = 0
while count < 3:
    print(f"Count is {count}")
    count += 1


### 5. FUNCTIONS
#A block of code which only runs when it is called.

def greet_user(username, greeting="Hello"):
    """Returns a formatted greeting."""
    return f"{greeting}, {username}!"

message = greet_user("Alice")
print(message)


### 6. DATA STRUCTURES (Lists, Dictionaries, Sets, Tuples)
#Python's built-in collections to manage data efficiently.

# List: Ordered and changeable (Mutable)
fruits = ["apple", "banana"]
fruits.append("cherry")

# Dictionary: Key-value pairs
user_data = {"id": 1, "role": "Admin"}
print(user_data["role"])

# Tuple: Ordered and unchangeable (Immutable)
coordinates = (10.5, 20.0)

# Set: Unordered, no duplicate elements
unique_ids = {101, 102, 101} # Results in {101, 102}


### 7. OBJECT-ORIENTED PROGRAMMING (OOP)
#Organizing code into objects that combine data and behavior.


class Robot:
    # The Constructor
    def __init__(self, name):
        self.name = name  # Attribute

    # Method
    def say_hi(self):
        print(f"Beep boop! I am {self.name}")

# Creating an instance (Object)
my_bot = Robot("R2-D2")
my_bot.say_hi()


### 8. EXCEPTION HANDLING
#Managing errors gracefully to prevent crashes.


try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: You cannot divide by zero!")
finally:
    print("Execution finished.")


### 9. ASYNCHRONOUS PROGRAMMING
#Handling tasks that might take time (like API calls) without blocking the program.


import asyncio

async def fetch_data():
    print("Start fetching...")
    await asyncio.sleep(1) # Simulates an I/O task
    print("Data recovered!")

# To run: asyncio.run(fetch_data())
