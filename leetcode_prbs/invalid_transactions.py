# Problem Invalid transactions
# 1169. Invalid Transactions
'''
A transaction is possibly invalid if:
-the amount exceeds $1000, or;
-if it occurs within (and including) 60 minutes of another transaction with the same name in a different city.
-You are given an array of strings transaction where transactions[i] consists of comma-separated values representing the name, time (in minutes), amount, and city of the transaction.
Return a list of transactions that are possibly invalid. You may return the answer in any order.
eg. Input: transactions = ["alice,20,800,mtv","alice,50,1200,mtv"]
    Output: ["alice,50,1200,mtv"]
Approach: parse the string, and split it on the delimiter, hashmap is ideal to store based on name as per condition  #2 above and check amt and time proximity.
'''
import collections

def getInvalidTransaction(arr):
    count = collections.defaultdict(list)
    inValidset = set()
    result = []
    if len(arr) < 1:
        return []
    for index, txn in enumerate(arr):
        name, sec, amt, city = txn.split(',')
        count[name].append((sec, city, index))
        if int(amt) > 1000:
            inValidset.add(index)
        for s, c, index2 in count[name]:
            if abs (int(s) - int(sec)) < 60 and c!= city:
                inValidset.add(index)
                inValidset.add(index2)
    for num in inValidset:
        result.append(arr[num])

    return result

def main():
    #Testcase1
    transactions = ["alice,20,800,mtv","bob,50,1200,mtv","alice,30,900,bom","bob,50,1200,mtv"]
    print (getInvalidTransaction(transactions))

main()
