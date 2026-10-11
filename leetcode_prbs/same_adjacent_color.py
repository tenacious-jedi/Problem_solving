#2672. Number of Adjacent Elements With the Same Color
#You are given an integer n representing an array colors of length n where all elements are set to 0's meaning uncolored. You are also given a 2D integer array queries where queries[i] = [indexi, colori]. For the ith query:

#Set colors[indexi] to colori.
#Count the number of adjacent pairs in colors which have the same color (regardless of colori).
#Return an array answer of the same length as queries where answer[i] is the answer to the ith query.import collections
from collections import Counter

def colorTheArray(n, queries):
    colors = [0] * n
    count =0
    result =[]
    for x,c in queries:
        old = colors[x]
        if x > 0:
            if old != 0 and old == colors[x-1]:
                count -=1
            if c == colors[x-1]:
                count +=1 
        if x < n-1:
            if old !=0 and old == colors[x+1]:
                count -=1
            if c == colors[x+1]:
                count +=1
        colors[x] =c 
        result.append(count)
    return result


def main():
    n = 4
    queries = [[0,2],[1,2],[3,1],[1,1],[2,1]]
    print (colorTheArray(n, queries))
main()
