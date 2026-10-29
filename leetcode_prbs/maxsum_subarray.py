#53. Maximum Subarray
#Given an integer array nums, find the subarray with the largest sum, and return its sum.
#Example 1: Input: nums = [-2,1,-3,4,-1,2,1,-5,4] Output: 6
#Explanation: The subarray [4,-1,2,1] has the largest sum 6.


def maxSubArray(arr):
    left = 0
    currentSum = 0
    maxSum = arr[0]                      
    for right in range(len(arr)):
        if currentSum < 0:               
            currentSum = 0               
            left = right                 
        currentSum += arr[right]         
        maxSum = max(maxSum, currentSum) 
    return maxSum                        

def main():
    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print(maxSubArray(arr))   # 6

main()
