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
