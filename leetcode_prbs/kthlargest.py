#Given an integer array nums and an integer k, return the kth largest element in the array.Note that it is the kth largest element in the sorted order, not the kth distinct element. Can you solve it without sorting?
#Example 1:
#Input: nums = [3,2,1,5,6,4], k = 2
#Output: 5
#Approach : we can  the heapq datastructure which is a priority queue. once you heapify the array, root is always the min element. inorder to not transform the array in place we use a copy of the array.nsmallest or nlargest can directly be used here. 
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
def findKSmallest2(nums2,k):
    smallestnum = heapq.nsmallest(k, nums2)[k - 1]
    print(f'The {k} smallest number in the heap is :{smallestnum}')
    return smallestnum
    

def find_KthSmallest(arr, k):
    heapq.heapify(arr)
    for _ in range(k - 1):
        heapq.heappop(arr)       
    return heapq.heappop(arr)
    return 
