#Find Pivot Index
#724. Leetcode Find Pivot Index
#Given an array of integers nums, calculate the pivot index of this array.
#The pivot index is the index where the sum of all the numbers strictly to the left of the index is equal to the sum of all the numbers strictly to the index's right.
#If the index is on the left edge of the array, then the left sum is 0 because there are no elements to the left. This also applies to the right edge of the array.
#Return the leftmost pivot index. If no such index exists, return -1.
#Approach - precompute a right sums array for len(arr) plus +1 to account for edgd cases, last element. then iterate thru the array form the last element to the first calculating the right sum, adding left sum of elements beginning from index 0, if at any point they are requal, we have found the pivot index
import math
import collections

def findPivotIndex(nums):
    n = len(nums)
    if n == 0: return -1
    right_sums = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        right_sums[i] = right_sums[i+1] + nums[i]
    left_sum = 0
    for i in range(n):
        extreme_right_sum = right_sums[i+1]
        if left_sum == extreme_right_sum:
            return i
        left_sum += nums[i]
    return -1


