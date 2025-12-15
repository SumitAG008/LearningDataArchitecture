"""
Redis Caching Basics
====================
Understanding Redis data types and caching patterns.

Prerequisites:
    pip install redis

To run Redis locally:
    docker run -d -p 6379:6379 redis
"""

import redis
import json
from datetime import timedelta
from typing import Optional, Any
from dataclasses import dataclass, asdict


# =============================================================================
# 1. REDIS CONNECTION
# =============================================================================

# Basic connection
r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

# Connection pool (recommended for production)
pool = redis.ConnectionPool(host='localhost', port=6379, db=0)
r_pooled = redis.Redis(connection_pool=pool, decode_responses=True)


# =============================================================================
# 2. BASIC DATA TYPES
# =============================================================================

def string_examples():
    """Strings - simple key-value pairs."""
    # SET and GET
    r.set("user:1:name", "Alice")
    name = r.get("user:1:name")
    print(f"Name: {name}")

    # SET with expiration
    r.setex("session:abc123", timedelta(hours=1), "user_data_here")

    # Increment (atomic)
    r.set("page_views", 0)
    r.incr("page_views")
    r.incrby("page_views", 10)

    # Multiple keys
    r.mset({"key1": "value1", "key2": "value2"})
    values = r.mget(["key1", "key2"])


def hash_examples():
    """Hashes - store objects with multiple fields."""
    # Perfect for storing objects
    r.hset("user:1", mapping={
        "name": "Alice",
        "email": "alice@example.com",
        "age": "30"
    })

    # Get all fields
    user = r.hgetall("user:1")
    print(f"User: {user}")

    # Get single field
    email = r.hget("user:1", "email")

    # Increment a field
    r.hincrby("user:1", "age", 1)


def list_examples():
    """Lists - ordered collections, good for queues."""
    # Push to list
    r.rpush("queue:tasks", "task1", "task2", "task3")

    # Pop from list (queue behavior)
    task = r.lpop("queue:tasks")

    # Get range
    all_tasks = r.lrange("queue:tasks", 0, -1)

    # Blocking pop (for worker queues)
    # task = r.blpop("queue:tasks", timeout=5)


def set_examples():
    """Sets - unordered unique values."""
    # Add members
    r.sadd("tags:post:1", "python", "programming", "tutorial")
    r.sadd("tags:post:2", "python", "fastapi", "api")

    # Set operations
    common_tags = r.sinter("tags:post:1", "tags:post:2")  # Intersection
    all_tags = r.sunion("tags:post:1", "tags:post:2")      # Union

    # Check membership
    is_member = r.sismember("tags:post:1", "python")


def sorted_set_examples():
    """Sorted Sets - ordered by score, great for leaderboards."""
    # Add with scores
    r.zadd("leaderboard", {"alice": 100, "bob": 85, "charlie": 92})

    # Get top players
    top_3 = r.zrevrange("leaderboard", 0, 2, withscores=True)
    print(f"Top 3: {top_3}")

    # Get rank
    alice_rank = r.zrevrank("leaderboard", "alice")

    # Increment score
    r.zincrby("leaderboard", 10, "bob")


# =============================================================================
# 3. CACHING PATTERNS
# =============================================================================

@dataclass
class User:
    id: int
    name: str
    email: str


class CacheAside:
    """
    Cache-Aside Pattern (most common)
    1. Check cache first
    2. On miss, load from DB
    3. Store in cache
    """

    def __init__(self, redis_client: redis.Redis, ttl: int = 3600):
        self.redis = redis_client
        self.ttl = ttl

    def get_user(self, user_id: int) -> Optional[User]:
        cache_key = f"user:{user_id}"

        # 1. Check cache
        cached = self.redis.get(cache_key)
        if cached:
            data = json.loads(cached)
            return User(**data)

        # 2. Cache miss - load from database
        user = self._load_from_db(user_id)
        if user:
            # 3. Store in cache
            self.redis.setex(cache_key, self.ttl, json.dumps(asdict(user)))

        return user

    def _load_from_db(self, user_id: int) -> Optional[User]:
        """Simulated database lookup."""
        # In real code, this would query your database
        if user_id == 1:
            return User(id=1, name="Alice", email="alice@example.com")
        return None

    def invalidate(self, user_id: int) -> None:
        """Call when user is updated/deleted."""
        self.redis.delete(f"user:{user_id}")


class WriteThrough:
    """
    Write-Through Pattern
    1. Write to cache and DB simultaneously
    2. Ensures cache is always up to date
    3. Higher write latency, simpler reads
    """

    def update_user(self, user: User) -> None:
        cache_key = f"user:{user.id}"

        # Write to both cache and DB
        self.redis.setex(cache_key, 3600, json.dumps(asdict(user)))
        self._save_to_db(user)

    def _save_to_db(self, user: User) -> None:
        """Simulated database write."""
        pass


# =============================================================================
# 4. CACHE INVALIDATION STRATEGIES
# =============================================================================

"""
Common strategies:

1. TIME-BASED (TTL)
   - Set expiration time
   - Simple but data can be stale

2. EVENT-BASED
   - Invalidate on specific events (user update, etc.)
   - Precise but requires event system

3. VERSION-BASED
   - Include version in cache key
   - Increment version to invalidate

4. WRITE-INVALIDATE
   - Delete cache on write
   - Read will repopulate
"""

class VersionedCache:
    """Version-based cache invalidation."""

    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client

    def get_version(self, entity: str) -> int:
        version = self.redis.get(f"version:{entity}")
        return int(version) if version else 1

    def increment_version(self, entity: str) -> int:
        return self.redis.incr(f"version:{entity}")

    def get_cache_key(self, entity: str, id: int) -> str:
        version = self.get_version(entity)
        return f"{entity}:v{version}:{id}"


# =============================================================================
# 5. COMMON PATTERNS
# =============================================================================

def rate_limiter(user_id: str, limit: int = 100, window_seconds: int = 60) -> bool:
    """Simple rate limiter using Redis."""
    key = f"rate_limit:{user_id}"

    current = r.incr(key)
    if current == 1:
        r.expire(key, window_seconds)

    return current <= limit


def distributed_lock(lock_name: str, timeout: int = 10) -> bool:
    """Simple distributed lock."""
    lock_key = f"lock:{lock_name}"

    # SET NX (only if not exists) with expiration
    acquired = r.set(lock_key, "locked", nx=True, ex=timeout)
    return bool(acquired)


def release_lock(lock_name: str) -> None:
    """Release distributed lock."""
    r.delete(f"lock:{lock_name}")


# =============================================================================
# EXERCISES
# =============================================================================

# Exercise 1: Implement a session store
# - Store user sessions with 30-minute expiration
# - Support: create_session, get_session, extend_session, delete_session

# Exercise 2: Build a simple leaderboard
# - Add/update player scores
# - Get top N players
# - Get player's rank
# - Get players in a score range

# Exercise 3: Implement a cache with LRU-style behavior
# - Use sorted set with timestamp as score
# - Keep only the most recent N items


if __name__ == "__main__":
    try:
        # Test connection
        r.ping()
        print("Connected to Redis!")

        # Run examples
        string_examples()
        hash_examples()
        sorted_set_examples()

        # Test cache
        cache = CacheAside(r)
        user = cache.get_user(1)
        print(f"Cached user: {user}")

    except redis.ConnectionError:
        print("Could not connect to Redis. Make sure Redis is running.")
        print("Run: docker run -d -p 6379:6379 redis")
