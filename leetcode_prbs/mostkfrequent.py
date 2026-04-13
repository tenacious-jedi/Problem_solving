#Leetcode problem #347. Top K Frequent Elements
#Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order.
#Example 1:
#Input: nums = [1,1,1,2,2,3], k = 2
#Output: [1,2]


import collections
import heapq

def findKfrequent(arr, k):
    count = collections.defaultdict(int)
    for num in arr:
        count[num] +=1

    minheap = heapq.heapify(list(count.values()))
    for i in range(k):
        print (f'Printing {i}, {count.get(i)}')
    #kfrequent = heapq.nsmallest(k,minheap)[k-1]
    return heapq.nlargest(k, count.keys(), key=count.get)
    
def main():
    nums = [1,1,1,2,2,3]
    k = 2
    print(findKfrequent(nums, k))
main()
