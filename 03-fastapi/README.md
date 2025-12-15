# FastAPI Learning Path

## Why FastAPI?

- **Fast**: One of the fastest Python frameworks
- **Type Hints**: Built on Pydantic for automatic validation
- **Async Ready**: Full async/await support
- **Auto Documentation**: Swagger UI and ReDoc out of the box
- **Modern Python**: Uses Python 3.7+ features extensively

## Learning Path

### 1. Basics (`basics/`)
- Project structure
- Path and query parameters
- Request/response models
- Dependency injection

### 2. Projects (`projects/`)
- Complete API examples
- Database integration
- Authentication

## Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the application
uvicorn main:app --reload
```

## Key Concepts

### Pydantic Models
```python
from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    email: str
```

### Path Parameters
```python
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}
```

### Query Parameters
```python
@app.get("/items")
def list_items(skip: int = 0, limit: int = 10):
    return items[skip:skip + limit]
```

### Dependency Injection
```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()
```

## Documentation

After starting the server:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
