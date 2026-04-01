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
    obj.put(1, 100)
    obj.put(2, 200)
    obj.put(3, 300)
    obj.put(4, 400)
    obj.put(5, 500)
    print(obj.get(4))    
    obj.put(6, 600) 
    obj.put(7, 700)
    print(obj.get(7))       
    print(obj.get(4)) 
    
main()

'''
To better vizualize this, since I was initially a bit confused with the key priority of the hashmap and the DLL, i came up with the below order of put and get and tried printing the outputs, the understanding is the priority is not set by the key itself, rather it is the order in which the operations take place most relevant being get(). the analogy is in a full capacity room [LRU cache], it doesn't matter how important you were; if someone else was called out on more recently and the room is full, you're out(although you may have been called out on in the recent past).
Initial State: * List: [Head] <-> [Tail]
	•	HashMap: {}
1. put(1, 100)
	•	List: [Head] <-> [1:100] <-> [Tail]
	•	HashMap: { 1: Node(1) }
2. put(2, 200)
	•	List: [Head] <-> [2:200] <-> [1:100] <-> [Tail]
	•	HashMap: { 1: Node(1), 2: Node(2) }
3. put(3, 300)
	•	Action: Add 3, capacity is exceeded. Evict 1 (at the back).
	•	List: [Head] <-> [3:300] <-> [2:200] <-> [Tail]
	•	HashMap: { 2: Node(2), 3: Node(3) } (Key 1 is deleted).
4. put(4, 400)
	•	Action: Add 4, capacity is exceeded. Evict 2.
	•	List: [Head] <-> [4:400] <-> [3:300] <-> [Tail]
	•	HashMap: { 3: Node(3), 4: Node(4) }
5. put(5, 500)
	•	Action: Add 5, capacity is exceeded. Evict 3.
	•	List: [Head] <-> [5:500] <-> [4:400] <-> [Tail]
	•	HashMap: { 4: Node(4), 5: Node(5) }
6. get(4) → Returns 400
	•	Action: 4 is accessed, so it jumps to the front (MRU).
	•	List: [Head] <-> [4:400] <-> [5:500] <-> [Tail]
	•	HashMap: { 4: Node(4), 5: Node(5) }
7. put(6, 600)
	•	Action: Add 6, capacity is exceeded. Evict 5 (because 4 was just moved to the front!).
	•	List: [Head] <-> [6:600] <-> [4:400] <-> [Tail]
	•	HashMap: { 4: Node(4), 6: Node(6) }
8. put(7, 700)
	•	Action: Add 7, capacity is exceeded. Evict 4.
	•	List: [Head] <-> [7:700] <-> [6:600] <-> [Tail]
	•	HashMap: { 6: Node(6), 7: Node(7) }
'''
