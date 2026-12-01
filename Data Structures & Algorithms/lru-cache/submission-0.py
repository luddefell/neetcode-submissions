class LRUCache:

    def __init__(self, capacity: int):
        # intalize my capcity
        self.capacity = capacity
        # want to intialzie memory
        # want to keep track of key value pairs
        self.mappings = {}
        # want to keep track of LRU
        self.LRU_policy = deque()
        self.count = defaultdict(int)
        
    def get(self, key: int) -> int:
        # first check for value
        if key in self.mappings:
            # need to update LRU, remove it from LRU and put it as recently used
            # while maintaining average O(1) <- in order to do this need to check capacity
            self.LRU_policy.append(key)
            self.count[key] += 1
            # need to return value
            return self.mappings[key]
        # if not return -1
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.mappings:
            # if it does update LRU, then update value
            self.LRU_policy.append(key)
            self.count[key] += 1
            self.mappings[key] = value
        else:
            if (len(self.mappings)) == self.capacity:
                # evict
                while len(self.LRU_policy) > 0:
                    evicted = self.LRU_policy.popleft()
                    self.count[evicted] -= 1
                    if self.count[evicted] == 0:
                        break
                del self.mappings[evicted]
                self.mappings[key] = value
                self.LRU_policy.append(key)
                self.count[key] += 1
            else:
                self.mappings[key] = value
                self.LRU_policy.append(key)
                self.count[key] += 1

        # if not
            # if max evict. Else update LRU similar to earlier in this function

# Current strategy: enquene duplicates, and sort that out on an eviction                

        

