#373. Find K Pairs with Smallest Sums
#You are given two integer arrays nums1 and nums2 sorted in non-decreasing order and an integer k.
#Define a pair (u, v) which consists of one element from the first array and one element from the second array.
#Return the k pairs (u1, v1), (u2, v2), ..., (uk, vk) with the smallest sums.
#Example 1: Input: nums1 = [1,7,11], nums2 = [2,4,6], k = 3 Output: [[1,2],[1,4],[1,6]]
# The first 3 pairs are returned from the sequence: [1,2],[1,4],[1,6],[7,2],[7,4],[11,2],[7,6],[11,4],[11,6]
#Approach -The approach used is multiple Pointers with a Priority Queue. It essentially treats the problem as a "Merge K Sorted Lists" variation.
#we are creating a grid where rows represent nums1 and columns represent nums2, each row would be a sorted list because nums2 is already sorted.

import heapq

def kSmallestPairs(nums1, nums2, k):
    if not nums1 or not nums2 or k == 0:
        return []   
    res = []
    min_heap = []
    for i in range(min(len(nums1), k)):
        heapq.heappush(min_heap, (nums1[i] + nums2[0], i, 0))
    while min_heap and len(res) < k:
        curr_sum, i, j = heapq.heappop(min_heap)
        res.append([nums1[i], nums2[j]])
        # 3. If there is a next element in nums2, push the new pair
        if j + 1 < len(nums2):
            heapq.heappush(min_heap, (nums1[i] + nums2[j + 1], i, j + 1))           
    return res

def main():
# Example 1:
    nums1 = [1,7,11]
    nums2 = [2,4,6]
    k = 3
# Output: [[1,2],[1,4],[1,6]]
    print (kSmallestPairs(nums1, nums2, k))
main()

