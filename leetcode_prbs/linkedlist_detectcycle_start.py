#142. Linked List Cycle II
#Given the head of a linked list, return the node where the cycle begins. If there is no cycle, return null.
#There is a cycle in a linked list if there is some node in the list that can be reached again by continuously following the next pointer. Internally, pos is used to denote the index of the node that tail's next pointer is connected to (0-indexed). It is -1 if there is no cycle. Note that pos is not passed as a parameter.
#Do not modify the linked list.
#Input: head = [3,2,0,-4], pos = 1
#Output: tail connects to node index 1
#Explanation: There is a cycle in the linked list, where tail connects to the second node.




class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next                 


class LinkedList:
    def __init__(self, head=None):
        self.head = head                

    def findCycle(self):
        slow = fast = self.head
        print (f'Slow is at @ {slow.val} Fast is at {fast.val}')
        while fast and fast.next:
            slow = slow.next            
            fast = fast.next.next
            if slow == fast:
                return True
        return False                     
    
    def detectCycleNode(self, head):
        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                break
        if not fast and not fast.next:
            return None
        slow = self.head
        while slow != fast:
                slow = slow.next
                fast = fast.next
        return slow.val
