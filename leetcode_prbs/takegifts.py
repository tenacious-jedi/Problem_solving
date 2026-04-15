#Leetcode 2558. Take Gifts From the Richest Pile
#ou are given an integer array gifts denoting the number of gifts in various piles. Every second, you do the following:
#Choose the pile with the maximum number of gifts. If there is more than one pile with the maximum number of gifts, choose any. Reduce the number of gifts in the pile to the floor of the square root of the original number of gifts in the pile. Return the number of gifts remaining after k seconds.
#The final remaining gifts are [5,8,9,4,3], so the total number of gifts remaining is 29.

import heapq
import collections
import math

def pickGifts(gifts,k):
    result = []
    maxheap = [-num for num in gifts]
    heapq.heapify(maxheap)
    print (f'result is {maxheap}')
    
    for num in range(k):
        largestgift = -heapq.heappop(maxheap)
        print (f'result is {largestgift}')      
        smallestremaining = math.floor(math.sqrt(largestgift))
        heapq.heappush(maxheap,-smallestremaining)
    return -sum(maxheap)
       
def main():
    gifts = [25,64,9,4,100]
    k = 4
    print (pickGifts(gifts,k))
    
main()

