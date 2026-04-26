#56. Merge Intervals
#Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals, and return an array of the non-overlapping intervals that cover all the intervals in the input.
#56. Merge Intervals
#Example 1:
#Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
#Output: [[1,6],[8,10],[15,18]]
#Explanation: Since intervals [1,3] and [2,6] overlap, merge them into [1,6].

def mergeIntervals(arr):
    if len(arr) < 1:
        return

    arr.sort(key=lambda x: x[0])
    merged = [arr[0]]
    for i in range(1, len(arr)):
        current = arr[i]
        last_merged = merged[-1]

        if current[0] <= last_merged[1]:
            last_merged[1] = max(last_merged[1], current[1])
        else:
            merged.append(current)          
    return merged
