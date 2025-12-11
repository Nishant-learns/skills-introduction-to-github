# Welcome to Python!
# This is a comment. It starts with a hash symbol (#) and is ignored by Python.

# 1. Printing to the console
print("Hello, World! This is your first Python lesson.")
print("-" * 40) # This prints a separator line

# 2. Variables
# Variables are used to store data. You don't need to declare the type.
name = "Student"
age = 20
is_learning = True

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Is learning Python? {is_learning}")
print("-" * 40)

# 3. Loops
# Loops allow you to repeat a block of code.
print("Counting from 1 to 5:")
for i in range(1, 6):
    print(f"Count: {i}")

print("-" * 40)

# 4. Functions
# Functions are reusable blocks of code.
def greet(person_name):
    """
    This function takes a name and prints a greeting.
    """
    return f"Welcome, {person_name}! nice to meet you."

# Calling the function
greeting_message = greet("Jules")
print(greeting_message)

greeting_message_2 = greet(name)
print(greeting_message_2)

print("-" * 40)
print("End of lesson 1.")
