#Leetcode #18. 4Sum 
#Given an array nums of n integers, return an array of all the unique quadruplets [nums[a], nums[b], nums[c], nums[d]] such that:
#0 <= a, b, c, d < n
#a, b, c, and d are distinct.
#nums[a] + nums[b] + nums[c] + nums[d] == target
#You may return the answer in any order.
#Example 1: Input: nums = [1,0,-1,0,-2,2], target = 0
#Output: [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
#time ccomplexity: O(n^3)
#space complexity : O(n)

def fourSum(nums, target):
    nums.sort()
    n = len(nums)
    result = set()
    
    for i in range(n - 3):
        for j in range(i + 1, n - 2):
            seen = set()
            for k in range(j + 1, n):
                complement = target - nums[i] - nums[j] - nums[k]
                if complement in seen:
                    result.add(tuple(sorted([nums[i], nums[j], nums[k], complement])))
                seen.add(nums[k])
    return [list(four_nums) for four_nums in result]


def main():
    nums = [1,0,-1,0,-2,2]
    target = 0
    print (fourSum(nums, target))
    
main()
