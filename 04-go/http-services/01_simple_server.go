// Go HTTP Services - Building APIs
// =================================
// Run with: go run 01_simple_server.go
// Test with: curl http://localhost:8080/api/users

package main

import (
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"strconv"
	"strings"
	"sync"
)

// =============================================================================
// 1. DATA MODELS
// =============================================================================

type User struct {
	ID       int    `json:"id"`
	Username string `json:"username"`
	Email    string `json:"email"`
	Active   bool   `json:"active"`
}

type CreateUserRequest struct {
	Username string `json:"username"`
	Email    string `json:"email"`
}

type ErrorResponse struct {
	Error   string `json:"error"`
	Message string `json:"message"`
}

// =============================================================================
// 2. IN-MEMORY DATABASE
// =============================================================================

type UserStore struct {
	mu      sync.RWMutex
	users   map[int]User
	counter int
}

func NewUserStore() *UserStore {
	return &UserStore{
		users: make(map[int]User),
	}
}

func (s *UserStore) Create(username, email string) User {
	s.mu.Lock()
	defer s.mu.Unlock()

	s.counter++
	user := User{
		ID:       s.counter,
		Username: username,
		Email:    email,
		Active:   true,
	}
	s.users[s.counter] = user
	return user
}

func (s *UserStore) Get(id int) (User, bool) {
	s.mu.RLock()
	defer s.mu.RUnlock()
	user, ok := s.users[id]
	return user, ok
}

func (s *UserStore) GetAll() []User {
	s.mu.RLock()
	defer s.mu.RUnlock()

	users := make([]User, 0, len(s.users))
	for _, user := range s.users {
		users = append(users, user)
	}
	return users
}

func (s *UserStore) Delete(id int) bool {
	s.mu.Lock()
	defer s.mu.Unlock()

	if _, ok := s.users[id]; ok {
		delete(s.users, id)
		return true
	}
	return false
}

// Global store
var store = NewUserStore()

// =============================================================================
// 3. HTTP HANDLERS
// =============================================================================

// Helper: send JSON response
func jsonResponse(w http.ResponseWriter, status int, data interface{}) {
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(status)
	json.NewEncoder(w).Encode(data)
}

// Helper: send error response
func errorResponse(w http.ResponseWriter, status int, message string) {
	jsonResponse(w, status, ErrorResponse{
		Error:   http.StatusText(status),
		Message: message,
	})
}

// GET /api/health
func healthHandler(w http.ResponseWriter, r *http.Request) {
	jsonResponse(w, http.StatusOK, map[string]string{
		"status": "healthy",
	})
}

// GET /api/users
func listUsersHandler(w http.ResponseWriter, r *http.Request) {
	users := store.GetAll()
	jsonResponse(w, http.StatusOK, users)
}

// GET /api/users/{id}
func getUserHandler(w http.ResponseWriter, r *http.Request) {
	// Extract ID from URL path
	parts := strings.Split(r.URL.Path, "/")
	if len(parts) < 4 {
		errorResponse(w, http.StatusBadRequest, "Invalid URL")
		return
	}

	id, err := strconv.Atoi(parts[3])
	if err != nil {
		errorResponse(w, http.StatusBadRequest, "Invalid user ID")
		return
	}

	user, found := store.Get(id)
	if !found {
		errorResponse(w, http.StatusNotFound, "User not found")
		return
	}

	jsonResponse(w, http.StatusOK, user)
}

// POST /api/users
func createUserHandler(w http.ResponseWriter, r *http.Request) {
	var req CreateUserRequest

	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		errorResponse(w, http.StatusBadRequest, "Invalid JSON")
		return
	}

	// Validation
	if req.Username == "" || req.Email == "" {
		errorResponse(w, http.StatusBadRequest, "Username and email are required")
		return
	}

	user := store.Create(req.Username, req.Email)
	jsonResponse(w, http.StatusCreated, user)
}

// DELETE /api/users/{id}
func deleteUserHandler(w http.ResponseWriter, r *http.Request) {
	parts := strings.Split(r.URL.Path, "/")
	if len(parts) < 4 {
		errorResponse(w, http.StatusBadRequest, "Invalid URL")
		return
	}

	id, err := strconv.Atoi(parts[3])
	if err != nil {
		errorResponse(w, http.StatusBadRequest, "Invalid user ID")
		return
	}

	if !store.Delete(id) {
		errorResponse(w, http.StatusNotFound, "User not found")
		return
	}

	w.WriteHeader(http.StatusNoContent)
}

// =============================================================================
// 4. ROUTER
// =============================================================================

func usersRouter(w http.ResponseWriter, r *http.Request) {
	// Simple routing based on method and path
	switch r.Method {
	case http.MethodGet:
		if r.URL.Path == "/api/users" {
			listUsersHandler(w, r)
		} else {
			getUserHandler(w, r)
		}
	case http.MethodPost:
		createUserHandler(w, r)
	case http.MethodDelete:
		deleteUserHandler(w, r)
	default:
		errorResponse(w, http.StatusMethodNotAllowed, "Method not allowed")
	}
}

// =============================================================================
// 5. MIDDLEWARE
// =============================================================================

// Logging middleware
func loggingMiddleware(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		log.Printf("%s %s", r.Method, r.URL.Path)
		next.ServeHTTP(w, r)
	})
}

// CORS middleware
func corsMiddleware(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Access-Control-Allow-Origin", "*")
		w.Header().Set("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
		w.Header().Set("Access-Control-Allow-Headers", "Content-Type")

		if r.Method == http.MethodOptions {
			w.WriteHeader(http.StatusOK)
			return
		}

		next.ServeHTTP(w, r)
	})
}

// Chain middlewares
func chain(handler http.Handler, middlewares ...func(http.Handler) http.Handler) http.Handler {
	for i := len(middlewares) - 1; i >= 0; i-- {
		handler = middlewares[i](handler)
	}
	return handler
}

// =============================================================================
// MAIN
// =============================================================================

func main() {
	// Create router
	mux := http.NewServeMux()

	// Register routes
	mux.HandleFunc("/api/health", healthHandler)
	mux.HandleFunc("/api/users", usersRouter)
	mux.HandleFunc("/api/users/", usersRouter)

	// Apply middleware
	handler := chain(mux, loggingMiddleware, corsMiddleware)

	// Add some seed data
	store.Create("alice", "alice@example.com")
	store.Create("bob", "bob@example.com")

	// Start server
	addr := ":8080"
	fmt.Printf("Server starting on http://localhost%s\n", addr)
	fmt.Println("Endpoints:")
	fmt.Println("  GET    /api/health")
	fmt.Println("  GET    /api/users")
	fmt.Println("  GET    /api/users/{id}")
	fmt.Println("  POST   /api/users")
	fmt.Println("  DELETE /api/users/{id}")

	log.Fatal(http.ListenAndServe(addr, handler))
}

// =============================================================================
// EXERCISES
// =============================================================================

/*
Exercise 1: Add PUT /api/users/{id} to update a user

Exercise 2: Add query parameters to GET /api/users
- ?active=true/false - filter by active status
- ?limit=10 - limit results

Exercise 3: Add authentication middleware
- Check for "Authorization" header
- Return 401 if missing or invalid
*/
