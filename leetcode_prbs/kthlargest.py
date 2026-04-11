#Given an integer array nums and an integer k, return the kth largest element in the array.Note that it is the kth largest element in the sorted order, not the kth distinct element. Can you solve it without sorting?
#Example 1:
#Input: nums = [3,2,1,5,6,4], k = 2
#Output: 5

import heapq

def findKthLargest(nums, k):
    min_heap = []
    for num in nums:
        heapq.heappush(min_heap, num)
        if len(min_heap) > k:
            heapq.heappop(min_heap)
    return min_heap[0]

#kth smallest

def find_kth_smallest_min_heap(arr, k):
    heapq.heapify(arr)
    for _ in range(k - 1):
        heapq.heappop(arr)
        
    return heapq.heappop(arr)
    return 
