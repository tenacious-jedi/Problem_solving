#532. K-diff Pairs in an Array
#Given an array of integers nums and an integer k, return the number of unique k-diff pairs in the array.
#A k-diff pair is an integer pair (nums[i], nums[j]), where the following are true:
#0 <= i, j < nums.length
#i != j
#|nums[i] - nums[j]| == k
#Notice that |val| denotes the absolute value of val.
#Example 1:
#Input: nums = [3,1,4,1,5], k = 2
#Output: 2
#Explanation: There are two 2-diff pairs in the array, (1, 3) and (3, 5).
#Although we have two 1s in the input, we should only return the number of unique pairs
#Approach- Thinking of minheap seems like a good option, solution below. But on second thoughts, the we adjust the entire heap to maintain the min-heap property on every scan after we pop the smallest.
#   The other approach is to use  hashmap, shown below, which  seems to be a better option.
#Time complexity - O(n)
#Space complexity - O(n)

import heapq

def findPairs2(nums, k):
    if len(nums) == 0 or k < 0:
        return 0
    count = 0
    seen = {}
    for i in range(len(nums)):
        if nums[i] not in seen:
            seen[nums[i]] = 1
        else:
            seen[nums[i]] += 1
    for i in seen:
        if k == 0:
            if seen[i] > 1:
                count += 1
        else:
            if i + k in seen:
                count += 1
    return count


def findPairs(nums, k):
    if len(nums) == 0 or k < 0:
        return 0
    count = 0
    seen = set()
    heap = []
    for i in range(len(nums)):
        heapq.heappush(heap, nums[i])
    while len(heap) > 1:
        curr = heapq.heappop(heap)
        for i in range(len(heap)):
            if abs(curr - heap[i]) == k:
                pair = (min(curr, heap[i]), max(curr, heap[i]))
                if pair not in seen:
                    seen.add(pair)
                    count += 1
    return count

def main():
    nums = [3,1,4,1,5]
    k = 2
    print (findPairs(nums, k))

main()
