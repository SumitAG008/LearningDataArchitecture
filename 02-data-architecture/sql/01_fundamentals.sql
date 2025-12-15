-- =============================================================================
-- SQL Fundamentals - PostgreSQL
-- =============================================================================
-- Practice these queries to build strong SQL skills.
-- Recommended: Use PostgreSQL with a tool like pgAdmin or DBeaver.

-- =============================================================================
-- 1. CREATING TABLES
-- =============================================================================

-- Users table with common constraints
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

-- Products with foreign key relationship
CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT
);

CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    price DECIMAL(10, 2) NOT NULL CHECK (price >= 0),
    category_id INTEGER REFERENCES categories(id),
    stock_quantity INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Orders with user relationship
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    total_amount DECIMAL(10, 2) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE order_items (
    id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(id),
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(10, 2) NOT NULL
);


-- =============================================================================
-- 2. BASIC QUERIES (CRUD)
-- =============================================================================

-- INSERT
INSERT INTO users (username, email, password_hash)
VALUES ('alice', 'alice@example.com', 'hashed_password_here');

-- SELECT
SELECT * FROM users WHERE is_active = TRUE;
SELECT username, email FROM users WHERE created_at > '2024-01-01';

-- UPDATE
UPDATE users
SET is_active = FALSE
WHERE username = 'alice';

-- DELETE
DELETE FROM users WHERE id = 1;


-- =============================================================================
-- 3. JOINS - Combining Data from Multiple Tables
-- =============================================================================

-- INNER JOIN - Only matching rows
SELECT
    o.id AS order_id,
    u.username,
    o.total_amount,
    o.created_at
FROM orders o
INNER JOIN users u ON o.user_id = u.id;

-- LEFT JOIN - All from left table, matching from right
SELECT
    u.username,
    COUNT(o.id) AS order_count
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
GROUP BY u.username;

-- Multiple JOINs
SELECT
    o.id AS order_id,
    u.username,
    p.name AS product_name,
    oi.quantity,
    oi.unit_price
FROM orders o
JOIN users u ON o.user_id = u.id
JOIN order_items oi ON o.id = oi.order_id
JOIN products p ON oi.product_id = p.id;


-- =============================================================================
-- 4. AGGREGATIONS
-- =============================================================================

-- COUNT, SUM, AVG, MIN, MAX
SELECT
    COUNT(*) AS total_orders,
    SUM(total_amount) AS revenue,
    AVG(total_amount) AS avg_order_value,
    MIN(total_amount) AS smallest_order,
    MAX(total_amount) AS largest_order
FROM orders;

-- GROUP BY with HAVING
SELECT
    category_id,
    COUNT(*) AS product_count,
    AVG(price) AS avg_price
FROM products
GROUP BY category_id
HAVING COUNT(*) > 5
ORDER BY avg_price DESC;


-- =============================================================================
-- 5. WINDOW FUNCTIONS
-- =============================================================================

-- Running total
SELECT
    id,
    created_at,
    total_amount,
    SUM(total_amount) OVER (ORDER BY created_at) AS running_total
FROM orders;

-- Rank products by price within category
SELECT
    name,
    category_id,
    price,
    RANK() OVER (PARTITION BY category_id ORDER BY price DESC) AS price_rank
FROM products;

-- Previous/next order comparison
SELECT
    id,
    total_amount,
    LAG(total_amount) OVER (ORDER BY created_at) AS prev_order,
    LEAD(total_amount) OVER (ORDER BY created_at) AS next_order
FROM orders;


-- =============================================================================
-- 6. SUBQUERIES AND CTEs
-- =============================================================================

-- Subquery in WHERE
SELECT * FROM products
WHERE price > (SELECT AVG(price) FROM products);

-- Common Table Expression (CTE)
WITH monthly_sales AS (
    SELECT
        DATE_TRUNC('month', created_at) AS month,
        SUM(total_amount) AS revenue
    FROM orders
    GROUP BY DATE_TRUNC('month', created_at)
)
SELECT
    month,
    revenue,
    revenue - LAG(revenue) OVER (ORDER BY month) AS revenue_change
FROM monthly_sales;


-- =============================================================================
-- 7. INDEXES
-- =============================================================================

-- B-tree index (default, good for equality and range queries)
CREATE INDEX idx_users_email ON users(email);

-- Composite index
CREATE INDEX idx_orders_user_date ON orders(user_id, created_at);

-- Partial index
CREATE INDEX idx_active_users ON users(username) WHERE is_active = TRUE;

-- Check query execution plan
EXPLAIN ANALYZE SELECT * FROM users WHERE email = 'alice@example.com';


-- =============================================================================
-- EXERCISES
-- =============================================================================

-- Exercise 1: Find the top 5 customers by total spending
-- Hint: JOIN orders with users, SUM, GROUP BY, ORDER BY, LIMIT

-- Exercise 2: Find products that have never been ordered
-- Hint: LEFT JOIN with order_items, check for NULL

-- Exercise 3: Calculate month-over-month revenue growth percentage
-- Hint: Use CTE with window functions
