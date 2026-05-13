#Leetcode 465
#Given a list of transactions, each transaction consists of two entities lender, receiver and the transaction amount, find a way to perform the transactions with the minimum number of transactions
#Example:
#Input: [[0,1,10], [2,0,5]] 
#Output: Minimum Transactions: 2.
#Time complexity -O(N!) - N numbr of people without a zero balance. 

import collections

def minimumTransfers(transactions):
        balance = collections.defaultdict(int)
        for frm, to, amt in transactions:
            balance[frm] -= amt
            balance[to] += amt
        debtarr = [v for v in balance.values() if v != 0]
        
        def dfs(start):
            while start < len(debtarr) and debtarr[start] == 0:
                start += 1
            if start == len(debtarr):
                return 0
            min_txn = float('inf')
            for i in range(start + 1, len(debtarr)):
                if debtarr[start] * debtarr[i] < 0:
                    debtarr[i] += debtarr[start]
                    min_txn = min(min_txn, 1 + dfs(start + 1))
                    debtarr[i] -= debtarr[start]
            return min_txn if min_txn != float('inf') else 0
        return dfs(0)

def main():
    transactions = [[0,1,10], [2,0,5]]
    print (minimumTransfers(transactions))
main()


