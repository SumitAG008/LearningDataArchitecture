"""
FastAPI Basics - Hello World and Core Concepts
===============================================

Run with: uvicorn 01_hello_world:app --reload
Docs at: http://localhost:8000/docs
"""

from fastapi import FastAPI, HTTPException, Query, Path, Depends
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from enum import Enum

# =============================================================================
# 1. APP CREATION
# =============================================================================

app = FastAPI(
    title="Learning FastAPI",
    description="A learning API for understanding FastAPI concepts",
    version="1.0.0"
)


# =============================================================================
# 2. BASIC ROUTES
# =============================================================================

@app.get("/")
def read_root():
    """Simple hello world endpoint."""
    return {"message": "Hello, World!"}


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


# =============================================================================
# 3. PATH PARAMETERS
# =============================================================================

@app.get("/users/{user_id}")
def get_user(user_id: int):
    """
    Get user by ID.

    The type hint `user_id: int` automatically:
    - Validates that user_id is an integer
    - Converts string to int
    - Returns 422 error if invalid
    """
    return {"user_id": user_id}


# Path with validation
@app.get("/items/{item_id}")
def get_item(
    item_id: int = Path(..., title="Item ID", ge=1, le=1000)
):
    """Get item with validated ID (must be 1-1000)."""
    return {"item_id": item_id}


# Enum for predefined values
class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


@app.get("/models/{model_name}")
def get_model(model_name: ModelName):
    """Get model by name (only predefined values allowed)."""
    return {"model": model_name, "message": f"Selected {model_name.value}"}


# =============================================================================
# 4. QUERY PARAMETERS
# =============================================================================

@app.get("/search")
def search_items(
    q: str,
    skip: int = 0,
    limit: int = Query(default=10, le=100),
    sort: Optional[str] = None
):
    """
    Search items with query parameters.

    - q: Required search query
    - skip: Offset for pagination (default 0)
    - limit: Max results (default 10, max 100)
    - sort: Optional sort field
    """
    return {
        "query": q,
        "skip": skip,
        "limit": limit,
        "sort": sort
    }


# =============================================================================
# 5. REQUEST BODY WITH PYDANTIC
# =============================================================================

class UserCreate(BaseModel):
    """User creation model with validation."""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    full_name: Optional[str] = None
    age: Optional[int] = Field(default=None, ge=0, le=150)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "username": "johndoe",
                    "email": "john@example.com",
                    "full_name": "John Doe",
                    "age": 30
                }
            ]
        }
    }


class UserResponse(BaseModel):
    """User response model."""
    id: int
    username: str
    email: EmailStr
    full_name: Optional[str] = None


# In-memory "database"
fake_users_db: dict[int, dict] = {}
user_id_counter = 0


@app.post("/users", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate):
    """
    Create a new user.

    Request body is automatically validated against UserCreate schema.
    Response is serialized according to UserResponse schema.
    """
    global user_id_counter
    user_id_counter += 1

    user_data = user.model_dump()
    user_data["id"] = user_id_counter
    fake_users_db[user_id_counter] = user_data

    return user_data


@app.get("/users", response_model=list[UserResponse])
def list_users(skip: int = 0, limit: int = 10):
    """List all users with pagination."""
    users = list(fake_users_db.values())
    return users[skip:skip + limit]


# =============================================================================
# 6. ERROR HANDLING
# =============================================================================

@app.get("/users/{user_id}/detail", response_model=UserResponse)
def get_user_detail(user_id: int):
    """Get user by ID with proper error handling."""
    if user_id not in fake_users_db:
        raise HTTPException(
            status_code=404,
            detail=f"User with id {user_id} not found"
        )
    return fake_users_db[user_id]


# =============================================================================
# 7. DEPENDENCY INJECTION
# =============================================================================

def get_current_user_id() -> int:
    """
    Simulated dependency that would normally:
    - Parse JWT token
    - Validate user
    - Return user ID
    """
    # In reality, this would check headers/cookies
    return 1


def common_parameters(
    skip: int = 0,
    limit: int = Query(default=10, le=100)
) -> dict:
    """Reusable query parameters."""
    return {"skip": skip, "limit": limit}


@app.get("/my-items")
def get_my_items(
    current_user: int = Depends(get_current_user_id),
    params: dict = Depends(common_parameters)
):
    """Get items for current user using dependency injection."""
    return {
        "user_id": current_user,
        "skip": params["skip"],
        "limit": params["limit"]
    }


# =============================================================================
# 8. ASYNC ENDPOINTS
# =============================================================================

import asyncio


@app.get("/async-example")
async def async_endpoint():
    """
    Async endpoint example.

    Use async when:
    - Calling async databases (asyncpg, motor)
    - Making HTTP requests (httpx)
    - Any I/O-bound async operations
    """
    await asyncio.sleep(0.1)  # Simulated async operation
    return {"message": "Async response"}


# =============================================================================
# EXERCISES
# =============================================================================

"""
Exercise 1: Create a CRUD API for "products"
- POST /products - Create product (name, price, description)
- GET /products - List products with pagination
- GET /products/{id} - Get single product
- PUT /products/{id} - Update product
- DELETE /products/{id} - Delete product

Exercise 2: Add query filtering to list endpoint
- Filter by price range (min_price, max_price)
- Filter by name (partial match)

Exercise 3: Add proper error handling
- 404 for not found
- 400 for invalid data
- Custom error response model
"""


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
