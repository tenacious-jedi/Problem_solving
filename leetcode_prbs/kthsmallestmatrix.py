#Leetcode 378. Kth Smallest Element in a Sorted Matrix
#Given an n x n matrix where each of the rows and columns is sorted in ascending order, return the kth smallest element in the matrix. Note that it is the kth smallest element in the sorted order, not the kth distinct element.
#You must find a solution with a memory complexity better than O(n2).
#Example 1:
#Input: matrix = [[1,5,9],[10,11,13],[12,13,15]], k = 8
#Output: 13
#Explanation: The elements in the matrix are [1,5,9,10,11,12,13,13,15], and the 8th smallest number is 13

import heapq
import collections
import math
import heapq

def kthSmallestinMatrix(matrix, k):
    n = len(matrix)
    min_heap = []
    
    for r in range(min(n, k)):
        heapq.heappush(min_heap, (matrix[r][0], r, 0))
    
    # Pop from heap k times
    count = 0
    while min_heap:
        val, r, c = heapq.heappop(min_heap)
        count += 1
        if count == k:
            return val
        if c + 1 < n:
            heapq.heappush(min_heap, (matrix[r][c + 1], r, c + 1))       
    return -1
