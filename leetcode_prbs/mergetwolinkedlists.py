#21. Merge Two Sorted Lists
#You are given the heads of two sorted linked lists list1 and list2.
#Merge the two lists into one sorted list. The list should be made by splicing together the nodes of the first two lists.
#Return the head of the merged linked list.

#from typing_extensions import List
class ListNode():
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode(0)
        current = dummy
        
        while list1 and list2:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next
            current = current.next
        if list1:
            current.next = list1
        else:
            current.next = list2
        return dummy.next


# if the two lists are arrays, we use 2 pointer solution with i and j
def mergeTwoLists(arr1, arr2):
    i,j= 0,0
    result = []
    while i <len(arr1) and j<len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i +=1
        else:
            result.append(arr2[j])
            j +=1
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result
