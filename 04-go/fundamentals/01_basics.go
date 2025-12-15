// Go Fundamentals - Core Concepts
// ================================
// Run with: go run 01_basics.go

package main

import (
	"fmt"
	"strings"
)

// =============================================================================
// 1. VARIABLES AND TYPES
// =============================================================================

func variablesDemo() {
	// Explicit declaration
	var name string = "Alice"
	var age int = 30
	var height float64 = 5.9
	var isActive bool = true

	// Type inference with :=
	city := "New York"   // inferred as string
	count := 42          // inferred as int
	pi := 3.14159        // inferred as float64

	// Multiple declarations
	var a, b, c int = 1, 2, 3

	// Zero values (default)
	var defaultInt int       // 0
	var defaultString string // ""
	var defaultBool bool     // false

	fmt.Println("Name:", name, "Age:", age, "Height:", height, "Active:", isActive)
	fmt.Println("City:", city, "Count:", count, "Pi:", pi)
	fmt.Println("a, b, c:", a, b, c)
	fmt.Println("Defaults:", defaultInt, defaultString, defaultBool)
}

// Constants
const (
	MaxRetries = 3
	Timeout    = 30
	AppName    = "LearningGo"
)

// =============================================================================
// 2. FUNCTIONS
// =============================================================================

// Basic function
func add(a, b int) int {
	return a + b
}

// Multiple return values (common pattern)
func divide(a, b float64) (float64, error) {
	if b == 0 {
		return 0, fmt.Errorf("division by zero")
	}
	return a / b, nil
}

// Named return values
func rectangle(width, height float64) (area, perimeter float64) {
	area = width * height
	perimeter = 2 * (width + height)
	return // naked return
}

// Variadic function
func sum(numbers ...int) int {
	total := 0
	for _, n := range numbers {
		total += n
	}
	return total
}

// Function as value
func operate(a, b int, op func(int, int) int) int {
	return op(a, b)
}

// =============================================================================
// 3. CONTROL FLOW
// =============================================================================

func controlFlowDemo() {
	// If/else
	score := 85
	if score >= 90 {
		fmt.Println("Grade: A")
	} else if score >= 80 {
		fmt.Println("Grade: B")
	} else {
		fmt.Println("Grade: C")
	}

	// If with initialization
	if err := doSomething(); err != nil {
		fmt.Println("Error:", err)
	}

	// Switch (no break needed!)
	day := "Monday"
	switch day {
	case "Monday", "Tuesday", "Wednesday", "Thursday", "Friday":
		fmt.Println("Weekday")
	case "Saturday", "Sunday":
		fmt.Println("Weekend")
	default:
		fmt.Println("Invalid day")
	}

	// For loop (the only loop in Go)
	for i := 0; i < 5; i++ {
		fmt.Println(i)
	}

	// For as while
	count := 0
	for count < 5 {
		count++
	}

	// For range
	fruits := []string{"apple", "banana", "cherry"}
	for index, fruit := range fruits {
		fmt.Printf("%d: %s\n", index, fruit)
	}

	// Infinite loop
	// for {
	//     // break to exit
	// }
}

func doSomething() error {
	return nil
}

// =============================================================================
// 4. STRUCTS
// =============================================================================

// Struct definition
type User struct {
	ID       int
	Username string
	Email    string
	Active   bool
}

// Method on struct
func (u User) FullInfo() string {
	return fmt.Sprintf("%s (%s)", u.Username, u.Email)
}

// Pointer receiver (can modify struct)
func (u *User) Deactivate() {
	u.Active = false
}

// Constructor pattern
func NewUser(id int, username, email string) *User {
	return &User{
		ID:       id,
		Username: username,
		Email:    email,
		Active:   true,
	}
}

// =============================================================================
// 5. INTERFACES
// =============================================================================

// Interface definition
type Greeter interface {
	Greet() string
}

// Types that implement Greeter (implicit implementation!)
type Person struct {
	Name string
}

func (p Person) Greet() string {
	return "Hello, I'm " + p.Name
}

type Robot struct {
	Model string
}

func (r Robot) Greet() string {
	return "Beep boop, I am " + r.Model
}

// Function accepting interface
func SayHello(g Greeter) {
	fmt.Println(g.Greet())
}

// =============================================================================
// 6. SLICES AND MAPS
// =============================================================================

func collectionsDemo() {
	// Slices (dynamic arrays)
	numbers := []int{1, 2, 3, 4, 5}
	numbers = append(numbers, 6, 7) // append returns new slice

	// Make with capacity
	buffer := make([]byte, 0, 1024)

	// Slice operations
	first3 := numbers[:3]  // [1, 2, 3]
	last3 := numbers[4:]   // [5, 6, 7]
	middle := numbers[2:5] // [3, 4, 5]

	fmt.Println("Numbers:", numbers)
	fmt.Println("First 3:", first3)
	fmt.Println("Last 3:", last3)
	fmt.Println("Middle:", middle)
	fmt.Println("Buffer cap:", cap(buffer))

	// Maps
	ages := map[string]int{
		"Alice": 30,
		"Bob":   25,
	}

	// Map operations
	ages["Charlie"] = 35       // add/update
	delete(ages, "Bob")        // delete
	age, exists := ages["Alice"] // check existence
	fmt.Printf("Alice age: %d, exists: %v\n", age, exists)

	// Iterate map
	for name, age := range ages {
		fmt.Printf("%s is %d\n", name, age)
	}
}

// =============================================================================
// 7. ERROR HANDLING (The Go Way)
// =============================================================================

func processData(data string) (string, error) {
	if data == "" {
		return "", fmt.Errorf("empty data provided")
	}
	return strings.ToUpper(data), nil
}

func errorHandlingDemo() {
	// Always check errors!
	result, err := processData("hello")
	if err != nil {
		fmt.Println("Error:", err)
		return
	}
	fmt.Println("Result:", result)

	// Handle error from divide
	quotient, err := divide(10, 0)
	if err != nil {
		fmt.Println("Error:", err)
	} else {
		fmt.Println("Quotient:", quotient)
	}
}

// =============================================================================
// MAIN
// =============================================================================

func main() {
	fmt.Println("=== Variables Demo ===")
	variablesDemo()

	fmt.Println("\n=== Functions Demo ===")
	fmt.Println("Add:", add(3, 5))
	fmt.Println("Sum:", sum(1, 2, 3, 4, 5))
	area, perimeter := rectangle(5, 3)
	fmt.Printf("Rectangle: area=%.2f, perimeter=%.2f\n", area, perimeter)

	// Function as value
	multiply := func(a, b int) int { return a * b }
	fmt.Println("Operate:", operate(4, 5, multiply))

	fmt.Println("\n=== Control Flow Demo ===")
	controlFlowDemo()

	fmt.Println("\n=== Structs Demo ===")
	user := NewUser(1, "alice", "alice@example.com")
	fmt.Println("User:", user.FullInfo())
	user.Deactivate()
	fmt.Println("Active:", user.Active)

	fmt.Println("\n=== Interfaces Demo ===")
	SayHello(Person{Name: "Alice"})
	SayHello(Robot{Model: "R2D2"})

	fmt.Println("\n=== Collections Demo ===")
	collectionsDemo()

	fmt.Println("\n=== Error Handling Demo ===")
	errorHandlingDemo()
}

// =============================================================================
// EXERCISES
// =============================================================================

/*
Exercise 1: Create a struct for a "Product" with methods
- Fields: ID, Name, Price, Quantity
- Method: TotalValue() float64
- Method: ApplyDiscount(percent float64)

Exercise 2: Implement a "Stringer" interface
- Any type with String() string method implements fmt.Stringer
- Create a type that prints nicely with fmt.Println

Exercise 3: Write a function that returns errors appropriately
- ValidateEmail(email string) error
- Check for @ symbol, non-empty, etc.
*/
