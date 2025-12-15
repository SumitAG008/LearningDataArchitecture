# Data Architecture Fundamentals

## Learning Path

### 1. Database Design (`database-design/`)
- Normalization forms (1NF, 2NF, 3NF, BCNF)
- Entity-Relationship modeling
- Indexing strategies
- Denormalization trade-offs

### 2. SQL (`sql/`)
- CRUD operations
- JOINs (INNER, LEFT, RIGHT, FULL)
- Aggregations and GROUP BY
- Window functions
- Transactions and ACID

### 3. Caching (`caching/`)
- When to cache
- Redis data types
- Cache invalidation strategies
- Cache patterns (aside, through, etc.)

### 4. Message Queues (`message-queues/`)
- Async processing concepts
- Pub/sub patterns
- Work queues
- Common systems (RabbitMQ, Redis, Kafka)

## Key Concepts

### ACID Properties
- **Atomicity**: All or nothing transactions
- **Consistency**: Database always in valid state
- **Isolation**: Concurrent transactions don't interfere
- **Durability**: Committed data persists

### CAP Theorem
Choose 2 of 3 in distributed systems:
- **Consistency**: All nodes see same data
- **Availability**: System always responds
- **Partition Tolerance**: Works despite network failures

### Data Modeling Patterns
1. **Star Schema** - Fact + dimension tables
2. **Snowflake Schema** - Normalized star schema
3. **Data Vault** - Hub, link, satellite pattern
