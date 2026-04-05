#Problem -rob adjacent houses, highest reward
#Leetcode 198. House Robber
#You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed, the only constraint stopping you from robbing each of them is that adjacent houses have security systems connected and it will automatically contact the police if two adjacent houses were broken into on the same night.Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.
#Example 1:
#Input: nums = [1,2,3,1]
#Output: 4
#Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3 Total amount you can rob = 1 + 3 = 4.

def robHouse(arr):
    i = len(arr)
    if i ==1:
        return arr[0]
    if i==2:
        return max(arr[0],arr[1])
    memo = {0:arr[0],1:max(arr[0],arr[1])}
    def solve(i):
        if i in memo:
            return memo[i]
        res = max(solve(i - 2) + arr[i], solve(i - 1))
        memo[i] = res
        return res
    return solve(len(arr) - 1)

#Fibonacci series
def fibonacci(n):
    memo = {0: 0, 1: 1}
    def solve(i):
        if i in memo:
            return memo[i]
        
        memo[i] = solve(i - 1) + solve(i - 2)
        return memo[i]
    return solve(n)

def main():
    #print (fib(8))
    #print(fibonacci(9))
    # Test
    arr = [1,2,3,1]
    print (robHouse(arr))
main()
