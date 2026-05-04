#Leetcode707. Design Linked List
# Time Complexity - Insertion at Head/tail or deletion at known node O(1)
# Space complexity - O(n)


import string

class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def appendAtEnd(self, val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            self.tail = new_node
            return
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def print_list(self):
        current = self.head
        while current:
            if current.next:
                print(current.val, end="--")
            else:
                print(current.val)  # last node, no arrow
            current = current.next

def main():
    dll = DoublyLinkedList()
    values = [10, 20, 30, 40, 50]
    for val in values:
        dll.appendAtEnd(val)
    print("Initial Doubly Linked List:")
    print(dll.print_list()) 

main()
