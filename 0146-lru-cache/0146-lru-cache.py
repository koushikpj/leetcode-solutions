from collections import deque
class LRUCache:
    def __init__(self, capacity):
        self.dq = deque()
        self.capacity = capacity 
        self.LRUCache = {} 
    def get(self, key):
        if key not in self.LRUCache: return -1 
        else:
            val = self.LRUCache[key]
            self.dq.remove(key) 
            self.dq.append(key)
             
            return val
    def put(self, key, value):
        if key not in self.LRUCache:
            if len(self.LRUCache)==self.capacity:
                val = self.dq.popleft() 
                del self.LRUCache[val]
                self.LRUCache[key] = value
                self.dq.append(key)
            else:
                self.LRUCache[key] = value 
                
                self.dq.append(key) 
        else:
            self.LRUCache[key]=value 
            self.dq.remove(key)
            self.dq.append(key)