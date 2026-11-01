#Leetcode26. Remove Duplicates from Sorted Array
#Given an integer array nums sorted in non-decreasing order, remove the duplicates in-place such that each unique element appears only once. The relative order of the elements should be kept the same.
#Consider the number of unique elements in nums to be k. After removing duplicates, return the number of unique elements k.
#Approach: classic slow and fast pointer problem. if slow and fast pointer elements are not same, advance slow pointer and put fast pointer element where the left pointer is, marking the boundary of elements without duplicates.

import string

def removeDuplicates(arr):
    slow = 0
    if not arr:
        return []
    for fast in range(1, len(arr)):
        if arr[slow] != arr[fast]:
            slow +=1
            arr[slow] = arr[fast]
    return slow+1


def main():
    array1 = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    print (removeDuplicates(array1))

main()
