from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key):
        if key not in self.cache:
            print(f"Key {key} not found")
            return -1
        self.cache.move_to_end(key)
        print(f"Get key {key}: {self.cache[key]}")
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            removed = self.cache.popitem(last=False)
            print(f"Removed least recently used key {removed[0]}")
        print(f"Put key {key} with value {value}")

    def display(self):
        print("Cache state (most recent last):", self.cache)


cache = LRUCache(3)
cache.put(1, 10)
cache.put(2, 20)
cache.put(3, 30)
cache.display()
cache.get(2)
cache.display()
cache.put(4, 40)
cache.display()
cache.get(1)