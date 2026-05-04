#264. Ugly Number II
#An ugly number is a positive integer whose prime factors are limited to 2, 3, and 5.
#Given an integer n, return the nth ugly number.
# Example 1: Input: n = 10 , Output: 12
#Explanation: [1, 2, 3, 4, 5, 6, 8, 9, 10, 12] is the sequence of the first 10 ugly numbers.
# Time complexity - O(nlogn)
# Space complexity - O(n)

import heapq

def nthUglyNumber(n):
    heap = [1]
    seen = {1}
    factors = [2, 3, 5]
    currentUgly = 1

    for _ in range(n):
        currentUgly = heapq.heappop(heap)
        for f in factors:
            newUgly = currentUgly * f
            if newUgly not in seen:
                seen.add(newUgly)
                heapq.heappush(heap, newUgly)            
    return currentUgly
