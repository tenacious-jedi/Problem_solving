#Fibonacci series
def fibonacci(n):
    memo = {0: 0, 1: 1}
    def solve(i):
        if i in memo:
            return memo[i]
        
        memo[i] = solve(i - 1) + solve(i - 2)
        return memo[i]
    return solve(n)

#Leetcode 198
def robHouse(arr):
    memo = {}

    def solve(i):
        if i < 0:
            return 0
        if i == 0:
            return arr[0]
        if i in memo:
            return memo[i]
        res = max(solve(i - 2) + arr[i], solve(i - 1))
        memo[i] = res
        return res
    return solve(len(arr) - 1)

def main():
    #print (fib(8))
    #print(fibonacci(9))
    # Test
    arr = [1,2,3,1]
    print (robHouse(arr))
main()
