"""
Python Fundamentals - Core Concepts
====================================
Work through these examples to understand Python basics.
"""

# =============================================================================
# 1. VARIABLES AND DATA TYPES
# =============================================================================

# Python is dynamically typed - no need to declare types
name = "Alice"          # str
age = 30                # int
height = 5.9            # float
is_developer = True     # bool
nothing = None          # NoneType

# Check types with type()
print(f"name is {type(name)}")
print(f"age is {type(age)}")

# Type conversion
age_str = str(age)      # "30"
height_int = int(height) # 5 (truncates, doesn't round)


# =============================================================================
# 2. CONTROL FLOW
# =============================================================================

# If/elif/else
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

# Ternary operator
status = "pass" if score >= 60 else "fail"

# For loops
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Range-based iteration
for i in range(5):      # 0, 1, 2, 3, 4
    print(i)

# Enumerate for index + value
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# While loops
count = 0
while count < 5:
    print(count)
    count += 1


# =============================================================================
# 3. FUNCTIONS
# =============================================================================

def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"

# Default arguments
def power(base: int, exponent: int = 2) -> int:
    """Calculate base raised to exponent."""
    return base ** exponent

# *args and **kwargs
def flexible_function(*args, **kwargs):
    """Accept any number of positional and keyword arguments."""
    print(f"Positional args: {args}")
    print(f"Keyword args: {kwargs}")

# Lambda functions
square = lambda x: x ** 2
numbers = [1, 2, 3, 4, 5]
squared = list(map(square, numbers))


# =============================================================================
# 4. EXERCISES
# =============================================================================

# Exercise 1: Write a function that returns the factorial of a number
def factorial(n: int) -> int:
    """Calculate n! (factorial of n)."""
    # TODO: Implement this
    pass

# Exercise 2: Write a function that checks if a string is a palindrome
def is_palindrome(text: str) -> bool:
    """Check if text reads the same forwards and backwards."""
    # TODO: Implement this
    pass

# Exercise 3: Write a function that finds the nth Fibonacci number
def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number."""
    # TODO: Implement this
    pass


if __name__ == "__main__":
    # Test your implementations
    print(greet("World"))
    print(power(2, 10))
    flexible_function(1, 2, 3, name="Alice", age=30)
