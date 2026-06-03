#Leetcode Given an array of intervals intervals where intervals[i] = [starti, endi], return the minimum number of intervals you need to remove to make the rest of the intervals non-overlapping. Note that intervals which only touch at a point are non-overlapping. For example, [1, 2] and [2, 3] are non-overlapping.
#Example 1:
#Input: intervals = [[1,2],[2,3],[3,4],[1,3]]
#Output: 1
#Explanation: [1,3] can be removed and the rest of the intervals are non-overlapping.
#Approach- Using the greedy method of finding and keeping intervals which end early incase of an overlap and discarding the other, so that we can we can minimize conflicts. 
#Time complexity: O(n log n).
#Space complexity: O(1)
def getOverlappingIntervals(intervals):
    result =[]
    removal_count =0
    intervals.sort(key = lambda x: x[1])
    current_endtime = intervals[0][1]
    for item in range(1,len(intervals)):
        if intervals[item][0] < current_endtime:
            removal_count +=1
        else:
            current_endtime = intervals[item][1]
        
    return removal_count

def main():
    intervals = [[1,2],[2,3],[3,4],[1,3]]
    print (getOverlappingIntervals(intervals))


main()
