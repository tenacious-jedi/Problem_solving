#724. Find Pivot Index
#Given an array of integers nums, calculate the pivot index of this array.
#The pivot index is the index where the sum of all the numbers strictly to the left of the index is equal to the sum of all the numbers strictly to the index's right.
#If the index is on the left edge of the array, then the left sum is 0 because there are no elements to the left. This also applies to the right edge of the array.
#Return the leftmost pivot index. If no such index exists, return -1.
import math
import collections

def findPivotIndex(arr):
    left, right = 0, 0
    pivot_index =0
    j= len(arr)
    for i in range(0, len(arr)):
        left,right = 0,0
        left += sum(arr[:i])
        right += sum(arr[i+1:])
        print (f'i is: {i}')
        print (f'left, right : {left} {right}')
        if left == right:
            pivot_index = i
            return pivot_index
        j -= 1
    return -1 
