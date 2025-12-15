"""
Python Data Structures - Collections Deep Dive
===============================================
Understanding when and how to use Python's built-in collections.
"""

from collections import defaultdict, Counter, namedtuple, deque
from typing import List, Dict, Set, Tuple

# =============================================================================
# 1. LISTS - Ordered, Mutable, Allows Duplicates
# =============================================================================

# Use when: Order matters, you need to modify elements, duplicates are OK
numbers: List[int] = [1, 2, 3, 4, 5]

# Common operations
numbers.append(6)           # Add to end
numbers.insert(0, 0)        # Insert at index
numbers.extend([7, 8, 9])   # Add multiple items
popped = numbers.pop()      # Remove and return last item
numbers.remove(5)           # Remove first occurrence of value

# List comprehensions (Pythonic way to create lists)
squares = [x**2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]
matrix = [[i*j for j in range(3)] for i in range(3)]

# Slicing
first_three = numbers[:3]   # [0, 1, 2]
last_three = numbers[-3:]   # Last 3 elements
reversed_list = numbers[::-1]  # Reverse the list


# =============================================================================
# 2. DICTIONARIES - Key-Value Pairs, Unordered*, Mutable
# =============================================================================
# *Note: Python 3.7+ maintains insertion order

# Use when: You need fast lookups by key, key-value associations
person: Dict[str, any] = {
    "name": "Alice",
    "age": 30,
    "city": "NYC"
}

# Common operations
person["email"] = "alice@example.com"  # Add/update
del person["city"]                      # Delete key
age = person.get("age", 0)              # Safe get with default
keys = person.keys()                    # View of keys
values = person.values()                # View of values
items = person.items()                  # View of (key, value) tuples

# Dict comprehensions
squared_dict = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# defaultdict - auto-initialize missing keys
word_count: Dict[str, int] = defaultdict(int)
for word in ["apple", "banana", "apple", "cherry", "banana", "apple"]:
    word_count[word] += 1

# Counter - specialized dict for counting
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
counter = Counter(words)
print(counter.most_common(2))  # [('apple', 3), ('banana', 2)]


# =============================================================================
# 3. SETS - Unordered, Mutable, No Duplicates
# =============================================================================

# Use when: You need unique values, membership testing, set operations
fruits: Set[str] = {"apple", "banana", "cherry"}
more_fruits: Set[str] = {"banana", "dragonfruit", "elderberry"}

# Common operations
fruits.add("fig")           # Add element
fruits.discard("apple")     # Remove (no error if missing)
fruits.remove("banana")     # Remove (raises KeyError if missing)

# Set operations (very useful!)
union = fruits | more_fruits              # All elements from both
intersection = fruits & more_fruits       # Common elements
difference = fruits - more_fruits         # In fruits but not in more_fruits
symmetric_diff = fruits ^ more_fruits     # In one but not both

# Membership testing is O(1) - very fast!
has_apple = "apple" in fruits

# Set comprehension
even_set = {x for x in range(20) if x % 2 == 0}


# =============================================================================
# 4. TUPLES - Ordered, Immutable
# =============================================================================

# Use when: Data shouldn't change, dictionary keys, function returns
coordinates: Tuple[float, float] = (10.5, 20.3)
rgb: Tuple[int, int, int] = (255, 128, 0)

# Unpacking
x, y = coordinates
r, g, b = rgb

# Named tuples - self-documenting tuples
Point = namedtuple("Point", ["x", "y"])
p = Point(10, 20)
print(f"x={p.x}, y={p.y}")  # Access by name


# =============================================================================
# 5. CHOOSING THE RIGHT DATA STRUCTURE
# =============================================================================

"""
| Structure | Ordered | Mutable | Duplicates | Use Case                    |
|-----------|---------|---------|------------|-----------------------------|
| list      | Yes     | Yes     | Yes        | General sequence            |
| dict      | Yes*    | Yes     | Keys: No   | Key-value lookups           |
| set       | No      | Yes     | No         | Unique items, membership    |
| tuple     | Yes     | No      | Yes        | Immutable sequence          |
| deque     | Yes     | Yes     | Yes        | Fast append/pop both ends   |

*Python 3.7+ dicts maintain insertion order
"""


# =============================================================================
# EXERCISES
# =============================================================================

# Exercise 1: Find common elements between two lists
def find_common(list1: List[int], list2: List[int]) -> List[int]:
    """Return sorted list of elements common to both lists."""
    # Hint: Use sets!
    # TODO: Implement this
    pass

# Exercise 2: Group words by their first letter
def group_by_first_letter(words: List[str]) -> Dict[str, List[str]]:
    """Return dict mapping first letters to lists of words."""
    # Hint: Use defaultdict!
    # TODO: Implement this
    pass

# Exercise 3: Find the most frequent element
def most_frequent(items: List[any]) -> any:
    """Return the most frequently occurring item."""
    # Hint: Use Counter!
    # TODO: Implement this
    pass


if __name__ == "__main__":
    # Quick demonstrations
    print("List operations:", squares[:5])
    print("Dict operations:", squared_dict)
    print("Set operations:", even_set)
    print("Counter:", counter)
