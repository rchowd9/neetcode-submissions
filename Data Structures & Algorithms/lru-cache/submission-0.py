from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Capacity must be a positive integer.")
        self.capacity = capacity
        self.cache = OrderedDict()  # Maintains insertion order

    def get(self, key: int) -> int:
        """Return the value if key exists, else -1."""
        if key in self.cache:
            # Move accessed key to the end (most recently used)
            self.cache.move_to_end(key)
            return self.cache[key]
        return -1

    def put(self, key: int, value: int) -> None:
        """Insert or update key-value pair."""
        if key in self.cache:
            # Update existing key and mark as recently used
            self.cache.move_to_end(key)
        self.cache[key] = value
        # Evict least recently used if over capacity
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)  # Remove first item (LRU)

# Example usage
if __name__ == "__main__":
    lru = LRUCache(2)
    lru.put(1, 1)
    lru.put(2, 2)
    print(lru.get(1))  # Output: 1
    lru.put(3, 3)      # Evicts key 2
    print(lru.get(2))  # Output: -1
    lru.put(4, 4)      # Evicts key 1
    print(lru.get(1))  # Output: -1
    print(lru.get(3))  # Output: 3
    print(lru.get(4))  # Output: 4
