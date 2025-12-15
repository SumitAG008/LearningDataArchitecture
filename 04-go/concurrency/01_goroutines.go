// Go Concurrency - Goroutines and Channels
// =========================================
// Run with: go run 01_goroutines.go

package main

import (
	"fmt"
	"sync"
	"time"
)

// =============================================================================
// 1. GOROUTINES - Lightweight Threads
// =============================================================================

func sayHello(name string) {
	for i := 0; i < 3; i++ {
		fmt.Printf("Hello from %s (%d)\n", name, i)
		time.Sleep(100 * time.Millisecond)
	}
}

func goroutineDemo() {
	fmt.Println("=== Goroutines Demo ===")

	// Start goroutines with 'go' keyword
	go sayHello("goroutine 1")
	go sayHello("goroutine 2")

	// Main continues immediately
	sayHello("main")

	// Wait for goroutines to finish
	time.Sleep(500 * time.Millisecond)
}

// =============================================================================
// 2. CHANNELS - Communication Between Goroutines
// =============================================================================

func channelDemo() {
	fmt.Println("\n=== Channels Demo ===")

	// Create an unbuffered channel
	messages := make(chan string)

	// Send in goroutine
	go func() {
		messages <- "Hello from goroutine!"
	}()

	// Receive in main
	msg := <-messages
	fmt.Println("Received:", msg)

	// Buffered channel (doesn't block until full)
	buffered := make(chan int, 3)
	buffered <- 1
	buffered <- 2
	buffered <- 3
	fmt.Println("Buffered:", <-buffered, <-buffered, <-buffered)
}

// =============================================================================
// 3. CHANNEL PATTERNS
// =============================================================================

// Worker pattern - process items from channel
func worker(id int, jobs <-chan int, results chan<- int) {
	for job := range jobs {
		fmt.Printf("Worker %d processing job %d\n", id, job)
		time.Sleep(100 * time.Millisecond)
		results <- job * 2
	}
}

func workerPoolDemo() {
	fmt.Println("\n=== Worker Pool Demo ===")

	jobs := make(chan int, 10)
	results := make(chan int, 10)

	// Start 3 workers
	for w := 1; w <= 3; w++ {
		go worker(w, jobs, results)
	}

	// Send 5 jobs
	for j := 1; j <= 5; j++ {
		jobs <- j
	}
	close(jobs)

	// Collect results
	for i := 1; i <= 5; i++ {
		result := <-results
		fmt.Println("Result:", result)
	}
}

// =============================================================================
// 4. SELECT - Multiplexing Channels
// =============================================================================

func selectDemo() {
	fmt.Println("\n=== Select Demo ===")

	ch1 := make(chan string)
	ch2 := make(chan string)

	go func() {
		time.Sleep(100 * time.Millisecond)
		ch1 <- "one"
	}()

	go func() {
		time.Sleep(200 * time.Millisecond)
		ch2 <- "two"
	}()

	// Select waits on multiple channels
	for i := 0; i < 2; i++ {
		select {
		case msg1 := <-ch1:
			fmt.Println("Received from ch1:", msg1)
		case msg2 := <-ch2:
			fmt.Println("Received from ch2:", msg2)
		}
	}
}

// Timeout pattern
func timeoutDemo() {
	fmt.Println("\n=== Timeout Demo ===")

	ch := make(chan string)

	go func() {
		time.Sleep(2 * time.Second)
		ch <- "result"
	}()

	select {
	case result := <-ch:
		fmt.Println("Got:", result)
	case <-time.After(1 * time.Second):
		fmt.Println("Timeout!")
	}
}

// =============================================================================
// 5. SYNC PACKAGE
// =============================================================================

func waitGroupDemo() {
	fmt.Println("\n=== WaitGroup Demo ===")

	var wg sync.WaitGroup

	for i := 1; i <= 3; i++ {
		wg.Add(1)
		go func(id int) {
			defer wg.Done()
			fmt.Printf("Worker %d starting\n", id)
			time.Sleep(100 * time.Millisecond)
			fmt.Printf("Worker %d done\n", id)
		}(i)
	}

	wg.Wait() // Block until all workers done
	fmt.Println("All workers completed")
}

func mutexDemo() {
	fmt.Println("\n=== Mutex Demo ===")

	var mu sync.Mutex
	counter := 0
	var wg sync.WaitGroup

	// Without mutex, this would have race conditions
	for i := 0; i < 100; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			mu.Lock()
			counter++
			mu.Unlock()
		}()
	}

	wg.Wait()
	fmt.Println("Counter:", counter)
}

// =============================================================================
// 6. PRACTICAL EXAMPLE - Concurrent API Fetcher
// =============================================================================

type Result struct {
	URL  string
	Data string
	Err  error
}

func fetch(url string) Result {
	// Simulated HTTP request
	time.Sleep(100 * time.Millisecond)
	return Result{URL: url, Data: fmt.Sprintf("Data from %s", url)}
}

func fetchAll(urls []string) []Result {
	results := make(chan Result, len(urls))

	for _, url := range urls {
		go func(u string) {
			results <- fetch(u)
		}(url)
	}

	var allResults []Result
	for range urls {
		allResults = append(allResults, <-results)
	}

	return allResults
}

func fetcherDemo() {
	fmt.Println("\n=== Concurrent Fetcher Demo ===")

	urls := []string{
		"https://api.example.com/users",
		"https://api.example.com/products",
		"https://api.example.com/orders",
	}

	start := time.Now()
	results := fetchAll(urls)
	elapsed := time.Since(start)

	for _, r := range results {
		fmt.Printf("  %s: %s\n", r.URL, r.Data)
	}
	fmt.Printf("Fetched %d URLs in %v\n", len(results), elapsed)
}

// =============================================================================
// MAIN
// =============================================================================

func main() {
	goroutineDemo()
	channelDemo()
	workerPoolDemo()
	selectDemo()
	timeoutDemo()
	waitGroupDemo()
	mutexDemo()
	fetcherDemo()
}

// =============================================================================
// EXERCISES
// =============================================================================

/*
Exercise 1: Create a pipeline
- First stage: Generate numbers 1-10
- Second stage: Square each number
- Third stage: Print results

Exercise 2: Implement rate limiting
- Allow max 3 requests per second
- Use time.Tick or time.NewTicker

Exercise 3: Fan-out/Fan-in pattern
- Split work among multiple workers
- Collect all results into single channel
*/
