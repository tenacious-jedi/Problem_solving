# Leetcode 121 - Best time to buy and sell stock
#You are given an array prices where prices[i] is the price of a given stock on the ith day.You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock. Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0.

import collections

def getMaxProfit(arr):
    if not arr:
        return 0
    lowest = arr[0]
    maxprofit = 0
    for price in arr:
        if price < lowest:
            lowest = price
        else:
            diff = price - lowest
            if diff > maxprofit:
                maxprofit = diff        
    return maxprofit

# Leetcode 122 -Best time to buy and sell stock II.  You are given an integer array prices where prices[i] is the price of a given stock on the ith day. On each day, you may decide to buy and/or sell the stock. You can only hold at most one share of the stock at any time. However, you can sell and buy the stock multiple times on the same day, ensuring you never hold more than one share of the stock. Find and return the maximum profit you can achieve.
#Approach - since we can buy and sell multiple times, we can do the greedy approach where we store every possible upward trend. 1->3 looks best so we store 1->2 and 2->3
def getMaxProfit2(arr):
    maxprofit = 0
    for i in range(1, len(arr)):
        if arr[i] > arr[i-1]:
            profit = arr[i] - arr[i-1]
            maxprofit +=profit
    return maxprofit

def main():
    #Testcase
    arr = [7,1,5,3,6,4]
    print (getMaxProfit(arr))
    print (getMaxProfit2(arr))
main()

