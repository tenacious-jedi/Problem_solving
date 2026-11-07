#Given an integer array nums and an integer k, return the kth largest element in the array.Note that it is the kth largest element in the sorted order, not the kth distinct element. Can you solve it without sorting?
#Example 1:
#Input: nums = [3,2,1,5,6,4], k = 2
#Output: 5
#Approach : we can  the heapq datastructure which is a priority queue. once you heapify the array, root is always the min element. We can use the heapq functions nsmallest or nlargest can directly be used here.but we will use push elements onto the minheap and check if we have gine past k elements to pop. the root will be the kth element. For k smallest flip the logic to put -ve number onto the minheap since we dont have a max heap. the same logic can be used and return the root by multiplying it back by -1. 
# Time complexity- O(n)
# space complexity -O(1) 

import heapq

def findKthLargest(nums, k):
    min_heap = []
    for num in nums:
        heapq.heappush(min_heap, num)
        if len(min_heap) > k:
            heapq.heappop(min_heap)
    return min_heap[0]

#kth smallest
#find k smallest number in an unsorted array. can be solved using different methods of the 
#heapq, below are  both.

#kth Smallest
def getKthSmallest(arr,k):
    minheap =[]
    for num in arr:
        heapq.heappush(minheap, -num)
        if len(minheap) > k:
            heapq.heappop(minheap)
    return minheap[0] * (-1)    

def find_KthSmallest(arr, k):
    heapq.heapify(arr)
    for _ in range(k - 1):
        heapq.heappop(arr)       
    return heapq.heappop(arr)
    return 


#Kth smallest in a matrix


def kthSmallest(matrix, k):
    maxHeap = []
    for row in matrix:
        for num in row:
            heapq.heappush(maxHeap, -num)
            if len(maxHeap) > k:
                heapq.heappop(maxHeap)
    return -maxHeap[0]
