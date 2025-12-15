"""
Modern Python - Type Hints and Dataclasses
==========================================
Python 3.9+ features for better code quality and maintainability.
"""

from dataclasses import dataclass, field
from typing import Optional, Union, Callable, TypeVar, Generic
from datetime import datetime
from enum import Enum, auto


# =============================================================================
# 1. TYPE HINTS - Document expected types, catch errors early
# =============================================================================

# Basic type hints
def greet(name: str) -> str:
    return f"Hello, {name}!"

def add_numbers(a: int, b: int) -> int:
    return a + b

# Optional - can be None
def find_user(user_id: int) -> Optional[str]:
    """Returns username or None if not found."""
    users = {1: "alice", 2: "bob"}
    return users.get(user_id)

# Union - multiple possible types
def process_input(data: Union[str, bytes]) -> str:
    if isinstance(data, bytes):
        return data.decode("utf-8")
    return data

# Python 3.10+ uses | instead of Union
# def process_input(data: str | bytes) -> str:

# Collections with type hints
def process_numbers(numbers: list[int]) -> dict[str, int]:
    return {
        "sum": sum(numbers),
        "count": len(numbers),
        "max": max(numbers) if numbers else 0
    }

# Callable - function as parameter
def apply_operation(
    x: int,
    y: int,
    operation: Callable[[int, int], int]
) -> int:
    return operation(x, y)


# =============================================================================
# 2. DATACLASSES - Reduce boilerplate for data containers
# =============================================================================

@dataclass
class User:
    """A simple user dataclass."""
    username: str
    email: str
    age: int
    active: bool = True  # Default value

    # Auto-generated: __init__, __repr__, __eq__

@dataclass
class Product:
    """Product with computed field."""
    name: str
    price: float
    quantity: int = 0

    @property
    def total_value(self) -> float:
        return self.price * self.quantity

# Dataclass with factory default (for mutable defaults)
@dataclass
class Order:
    customer: str
    items: list[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)

# Frozen (immutable) dataclass
@dataclass(frozen=True)
class Point:
    x: float
    y: float

    def distance_from_origin(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5


# =============================================================================
# 3. ENUMS - Named constants with meaning
# =============================================================================

class Status(Enum):
    PENDING = "pending"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class Priority(Enum):
    LOW = auto()      # Auto-assigns 1
    MEDIUM = auto()   # Auto-assigns 2
    HIGH = auto()     # Auto-assigns 3
    CRITICAL = auto() # Auto-assigns 4

@dataclass
class Task:
    title: str
    status: Status = Status.PENDING
    priority: Priority = Priority.MEDIUM


# =============================================================================
# 4. GENERICS - Flexible type-safe containers
# =============================================================================

T = TypeVar("T")

class Stack(Generic[T]):
    """A generic stack implementation."""

    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> Optional[T]:
        return self._items.pop() if self._items else None

    def peek(self) -> Optional[T]:
        return self._items[-1] if self._items else None

    def is_empty(self) -> bool:
        return len(self._items) == 0


# Usage with type safety
int_stack: Stack[int] = Stack()
int_stack.push(1)
int_stack.push(2)

str_stack: Stack[str] = Stack()
str_stack.push("hello")


# =============================================================================
# 5. PRACTICAL EXAMPLE - API Response Model
# =============================================================================

@dataclass
class APIResponse(Generic[T]):
    """Generic API response wrapper."""
    success: bool
    data: Optional[T] = None
    error: Optional[str] = None
    timestamp: datetime = field(default_factory=datetime.now)

@dataclass
class UserData:
    id: int
    username: str
    email: str

# Type-safe response handling
def fetch_user(user_id: int) -> APIResponse[UserData]:
    try:
        # Simulated database lookup
        if user_id == 1:
            user = UserData(id=1, username="alice", email="alice@example.com")
            return APIResponse(success=True, data=user)
        return APIResponse(success=False, error="User not found")
    except Exception as e:
        return APIResponse(success=False, error=str(e))


# =============================================================================
# EXERCISES
# =============================================================================

# Exercise 1: Create a dataclass for a blog post
# Should have: title, content, author, published_date, tags (list), views (default 0)

# Exercise 2: Create an Enum for HTTP methods
# Should include: GET, POST, PUT, DELETE, PATCH

# Exercise 3: Add type hints to this function
def calculate_statistics(numbers):
    """Calculate min, max, mean, and median of numbers."""
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    return {
        "min": sorted_nums[0],
        "max": sorted_nums[-1],
        "mean": sum(sorted_nums) / n,
        "median": sorted_nums[n // 2] if n % 2 else (sorted_nums[n//2 - 1] + sorted_nums[n//2]) / 2
    }


if __name__ == "__main__":
    # Test dataclasses
    user = User("alice", "alice@example.com", 30)
    print(user)

    # Test frozen dataclass
    point = Point(3.0, 4.0)
    print(f"Distance from origin: {point.distance_from_origin()}")

    # Test enum
    task = Task("Learn Python", Status.ACTIVE, Priority.HIGH)
    print(task)

    # Test generic stack
    print(f"Stack peek: {int_stack.peek()}")

    # Test API response
    response = fetch_user(1)
    if response.success:
        print(f"Found user: {response.data}")
