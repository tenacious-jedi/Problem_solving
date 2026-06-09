#Leetcode #347. Top K Frequent Elements
#Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order.
#k most frequent numbers in an array
#Example 1:
#Input: nums = [1,1,1,2,2,3], k = 2
#Output: [1,2]

import heapq

def getTopKFrequentElements(arr, k):
    count =collections.defaultdict(int)
    minheap = []
    result = []
    for num in arr:
        count[num] +=1
    for keys, vals in count.items():
        heapq.heappush(minheap, (vals,keys))
        if len(minheap) > k:
            heapq.heappop(minheap)
    return [item[1] for item in minheap]
