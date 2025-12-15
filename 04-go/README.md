# Go Learning Path

## Why Learn Go After Python?

- **Different paradigm**: Statically typed, compiled language
- **Performance**: Near C-level speed with easier syntax
- **Concurrency**: Built-in goroutines and channels
- **Simplicity**: Small language, easy to learn
- **Great for**: APIs, CLI tools, microservices, infrastructure

## Learning Path

### 1. Fundamentals (`fundamentals/`)
- Variables, types, and constants
- Functions and methods
- Structs and interfaces
- Error handling
- Packages and modules

### 2. Concurrency (`concurrency/`)
- Goroutines
- Channels
- Select statement
- Sync package (WaitGroups, Mutexes)

### 3. HTTP Services (`http-services/`)
- Standard library net/http
- Routing
- Middleware
- JSON handling

## Setup

```bash
# Install Go from https://go.dev/dl/

# Check installation
go version

# Initialize a module
go mod init learning-go

# Run a file
go run main.go

# Build binary
go build -o app main.go
```

## Key Differences from Python

| Aspect | Python | Go |
|--------|--------|-----|
| Typing | Dynamic | Static |
| Compilation | Interpreted | Compiled |
| Concurrency | GIL limits threads | Goroutines |
| Error handling | Exceptions | Return values |
| OOP | Classes | Structs + Interfaces |

## Useful Resources

- [A Tour of Go](https://go.dev/tour/) - Interactive tutorial
- [Go by Example](https://gobyexample.com/) - Practical patterns
- [Effective Go](https://go.dev/doc/effective_go) - Best practices
