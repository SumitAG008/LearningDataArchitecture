//cmd/server/test-connection.go
package main

import (
	"fmt"
	"github.com/neo4j/neo4j-go-driver/v4/neo4j"
	"log"
)

func main() {
	// Explicitly use the credentials
	uri := "bolt://localhost:7687"
	username := "neo4j"
	password := "1qaz@WSX#EDC"  // Your password from .env
	
	// Create driver
	driver, err := neo4j.NewDriver(uri, neo4j.BasicAuth(username, password, ""))
	if err != nil {
		log.Fatalf("Failed to create driver: %v", err)
	}
	defer driver.Close()
	
	// Verify connectivity
	err = driver.VerifyConnectivity()
	if err != nil {
		log.Fatalf("Failed to verify connectivity: %v", err)
	}
	
	fmt.Println("Successfully connected to Neo4j!")
	
	// Run a simple test query
	session := driver.NewSession(neo4j.SessionConfig{
		AccessMode:   neo4j.AccessModeRead,
		DatabaseName: "aiorgstruc",
	})
	defer session.Close()
	
	result, err := session.Run("MATCH (n) RETURN count(n) AS count", nil)
	if err != nil {
		log.Fatalf("Failed to execute query: %v", err)
	}
	
	if result.Next() {
		record := result.Record()
		count, _ := record.Get("count")
		fmt.Printf("Database contains %v nodes\n", count)
	} else {
		log.Fatal("No results returned from query")
	}
}