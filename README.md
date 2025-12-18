# Temporal Key-Value Store

A Python implementation of a temporal key-value store that maintains versioned data with timestamps. Supports efficient O(log n) operations for both reads and writes.

## Installation

Requires the `sortedcontainers` package:

```bash
pip install sortedcontainers
```

## Usage

```python
from importlib import import_module

key_value_store = import_module("key-value-store")
TemporalKeyValueStore = key_value_store.TemporalKeyValueStore

store = TemporalKeyValueStore()
```

### Methods

#### `set(key: str, timestamp: int, value: Any) -> None`

Store a value for a key at a specific timestamp.

```python
store.set("user:1", 100, {"name": "Alice"})
store.set("user:1", 200, {"name": "Alice", "email": "alice@example.com"})
```

#### `get(key: str, timestamp: int) -> Optional[Any]`

Retrieve the value for a key at or before the given timestamp. Returns `None` if no value exists or the key was deleted at that time.

```python
store.set("a", 10, "value1")

store.get("a", 10)  # Returns "value1"
store.get("a", 15)  # Returns "value1" (most recent value at or before timestamp 15)
store.get("a", 5)   # Returns None (no value exists before timestamp 10)
```

#### `delete(key: str, timestamp: int) -> None`

Mark a key as deleted at a specific timestamp. The key's history is preserved, allowing retrieval of values before the deletion.

```python
store.set("a", 10, "value1")
store.delete("a", 20)

store.get("a", 15)  # Returns "value1"
store.get("a", 25)  # Returns None (deleted at timestamp 20)
```

## Example

```python
store = TemporalKeyValueStore()

# Track price changes over time
store.set("product:abc", 1000, 29.99)
store.set("product:abc", 2000, 24.99)  # Price drop
store.set("product:abc", 3000, 34.99)  # Price increase

# Query historical prices
store.get("product:abc", 1500)  # 29.99
store.get("product:abc", 2500)  # 24.99
store.get("product:abc", 5000)  # 34.99
```

## Running Tests

```bash
cd key-value-store
python test_key_value_store.py -v
```

## Time Complexity

| Operation | Complexity |
|-----------|------------|
| set       | O(log n)   |
| get       | O(log n)   |
| delete    | O(log n)   |

Where n is the number of timestamps for a given key.
