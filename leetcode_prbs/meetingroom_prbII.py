
#Meeting Rooms II (253)
#Same input. Return the minimum number of conference rooms needed so every meeting can happen.
#Input:  [[0, 30], [5, 10], [15, 20]]
#Output: 2          ([0, 30] needs its own room; the other two can share one)
#Input:  [[7, 10], [2, 4]]
#Output: 1



def numOfMeetingRooms(arr):
    minheap = []                                   
    sortedArr = sorted(arr, key=lambda x: x[0])    
    for start, end in sortedArr:                   
        if minheap and minheap[0] <= start:        
            heapq.heappop(minheap)                
        heapq.heappush(minheap, end)               
    return len(minheap)



