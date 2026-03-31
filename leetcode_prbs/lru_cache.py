#LRU cache
#Problem 146: Design a data structure that follows the constraints of a Least Recently Used (LRU) cache.
#Implement the LRUCache class:
#LRUCache(int capacity) Initialize the LRU cache with positive size capacity int get(int key) Return the value of the key if the key exists, otherwise return -1. void put(int key, int value) Update the value of the key if the key exists. Otherwise, add the key-value pair to the cache. If the number of keys exceeds the capacity from this operation, evict the least recently used key.The functions get and put must each run in O(1) average time complexity.

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} 
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def removeNode(self, node):
        #Remove node from its current neighbors
        prev_neighbor = node.prev
        next_neighbor = node.next
        
        prev_neighbor.next = next_neighbor
        next_neighbor.prev = prev_neighbor

    def addNodeToFront(self, node):
        current_first = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = current_first
        current_first.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            # It was accessed, so it's now the "Most Recently Used"
            self.removeNode(node)
            self.addNodeToFront(node)
            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.removeNode(self.cache[key])
        
        new_node = Node(key, value)
        self.cache[key] = new_node
        self.addNodeToFront(new_node)
        
        # Check if we exceeded capacity
        if len(self.cache) > self.capacity:
            # The Least Recently Used is the node just before the dummy tail
            lru_node = self.tail.prev
            self.removeNode(lru_node)
            
            # Remove from the dictionary so it's gone forever
            del self.cache[lru_node.key]

def main():
    obj = LRUCache(2)
    obj.put(1, 10)
    obj.put(2, 20)
    print(obj.get(1))    
    obj.put(3, 30)       
    print(obj.get(2)) 
    
main()
