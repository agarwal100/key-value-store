from sortedcontainers import SortedDict
from typing import Optional, Any


class TemporalKeyValueStore:
    """
    A temporal key-value store that supports versioned data with timestamps.
    Uses SortedDict for O(log n) insertions and O(log n) lookups.
    """
    
    def __init__(self):
        # For each key, store a SortedDict mapping timestamp -> value
        # None value indicates deletion
        self._data = {}
    
    def set(self, key: str, timestamp: int, value: Any) -> None:
        """Set a value for a key at a specific timestamp. O(log n)"""
        if key not in self._data:
            self._data[key] = SortedDict()
        self._data[key][timestamp] = value
    
    def get(self, key: str, timestamp: int) -> Optional[Any]:
        """
        Get the value for a key at or before the given timestamp. O(log n)
        Returns None if no value exists or if the key was deleted.
        """
        if key not in self._data:
            return None
        
        entries = self._data[key]
        if not entries:
            return None
        
        # Find the rightmost entry with timestamp <= given timestamp
        idx = entries.bisect_right(timestamp) - 1
        
        if idx < 0:
            return None
        
        value = entries.peekitem(idx)[1]
        # None indicates deletion
        return value if value is not None else None
    
    def delete(self, key: str, timestamp: int) -> None:
        """Mark a key as deleted at a specific timestamp. O(log n)"""
        self.set(key, timestamp, None)


if __name__ == "__main__":
    store = TemporalKeyValueStore()
    
    # Example usage
    store.set("a", 4, "value1")
    print(f"get('a', 5) = {store.get('a', 5)}")  # Should return "value1"
    print(f"get('a', 4) = {store.get('a', 4)}")  # Should return "value1"
    print(f"get('a', 3) = {store.get('a', 3)}")  # Should return None
    
    store.set("a", 10, "value2")
    print(f"get('a', 10) = {store.get('a', 10)}")  # Should return "value2"
    print(f"get('a', 7) = {store.get('a', 7)}")   # Should return "value1"
    
    store.delete("a", 15)
    print(f"get('a', 15) = {store.get('a', 15)}")  # Should return None
    print(f"get('a', 12) = {store.get('a', 12)}")  # Should return "value2"
