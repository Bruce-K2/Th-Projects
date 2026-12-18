# ==========================================
# 1. VARIABLES AND DATA TYPES
# ==========================================
# Variables are like boxes where you store data.
# You don't need to declare the type; Python figures it out!

name = "Alice"          # String (text) - must use quotes
age = 25                # Integer (whole number)
height = 5.6            # Float (decimal number)
is_student = True       # Boolean (True or False) - note the capital T!

print("--- 1. Variables ---")
print("Name:", name)
print("Age:", age)

# ==========================================
# 2. STRINGS AND F-STRINGS
# ==========================================
# F-strings (formatted strings) are the easiest way to combine text and variables.
# Just put an 'f' before the quotes and put variables inside curly braces {}.

print("\n--- 2. F-Strings ---")
greeting = f"Hello, my name is {name} and I am {age} years old."
print(greeting)

# ==========================================
# 3. LISTS (Collections of items)
# ==========================================
# A list holds multiple items in a specific order. Use square brackets [].

print("\n--- 3. Lists ---")
fruits = ["apple", "banana", "cherry"]
print("Original list:", fruits)

# You can add items, access them by index (starting at 0), or change them.
fruits.append('watermelon') # Adds to the end
fruits.append("orange") # Adds to the end
print("First fruit:", fruits[0]) # Prints "apple"
print("Updated list:", fruits)

# ==========================================
# 4. DICTIONARIES (Key-Value pairs)
# ==========================================
# A dictionary stores data in key:value pairs. Use curly braces {}.

print("\n--- 4. Dictionaries ---")
person = {
    "name": "Bob",
    "age": 30,
    "city": "New York"
}
print("This Person's city:", person["city"])
print("This Person's age:", person["age"])
print("This Person's name:", person["name"])

# ==========================================
# 5. CONDITIONAL STATEMENTS (if, elif, else)
# ==========================================
# This is how Python makes decisions. 
# IMPORTANT: Notice the colon (:) at the end of the lines and the indentation!

print("\n--- 5. Conditionals ---")
temperature = 10

if temperature > 25:
    print("It's bloody hot outside!")
elif temperature > 15:
    print("It's quite warm outside.")
else:
    print("It's a bit chilly innit.")

# ==========================================
# 6. LOOPS
# ==========================================
# Loops repeat a block of code.

print("\n--- 6. Loops ---")
# For loop: Iterates over a sequence (like our fruits list)
print("My fruits:")
for fruit in fruits:
    print("-", fruit)

# While loop: Runs as long as a condition is True
print("Countdown to blast off:")
count = 3
while count > 0:
    print(count)
    count -= 1 # This means count = count - 1
print("Blast off! 🚀")

# ==========================================
# 7. FUNCTIONS
# ==========================================
# Functions are reusable blocks of code. Use 'def' to define them.

print("\n--- 7. Functions ---")

def greet_user(user_name):
    """This is a docstring. It explains what the function does."""
    return f"Welcome to Python, {user_name}!"

# Call the function and store the result
welcome_message = greet_user("Bredgin Buoa")
print(welcome_message)

# ==========================================
# 8. USER INPUT (Interactive!)
# ==========================================
# The input() function pauses the program and waits for you to type something.

print("\n--- 8. Interactive Input ---")
# (Note: When you run this, you will need to type your answer in the terminal and press Enter)
your_name = input("What is your name? ")
print(f"Nice to meet you, {your_name}!")