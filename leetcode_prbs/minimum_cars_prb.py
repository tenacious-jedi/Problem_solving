#DESCRIPTION
#Given N cars and a list of rental requests (each with pickupTime, returnTime, and id), assign cars to maximize utilization while using the minimum number of cars possible. Each car can serve multiple requests as long as they don't overlap in time. For example, if Request A returns at time 5 and Request B picks up at time 5, the same car can serve both requests.
#Input:N = 3
#requests = [
#  {id: 1, pickup: 0, return: 5},
#  {id: 2, pickup: 2, return: 7},
#  {id: 3, pickup: 5, return: 9}]
#Output:
# 2
#]

import collections
import heapq
def preProcessRequests(requests):
    return sorted(requests, key = lambda x: x["pickup"])


def getNumOfCars(requests):
    sortedArray = preProcessRequests(requests)
    minheap = []
    
    for i in range(len(sortedArray)):
        start = sortedArray[i]["pickup"]
        end = sortedArray[i]["return"]
        #print (f'startTime is {start} endTime is {end}')
        if minheap and minheap[0] <= start:
            heapq.heappop(minheap)
        heapq.heappush(minheap,end)
        print (f'printing minheap: {minheap }')
    return len(minheap)


def main():
    requests = [
    {id: 1, "pickup": 6, "return": 17},
    {id: 2, "pickup": 2, "return": 5},
    {id: 3, "pickup": 5, "return": 9}]
    #print (preProcessRequests(requests))
    print (getNumOfCars(requests))


main()
