#Sorting Algorithm countingsort
#Time Complexity: O(n) 
#Space Complexity: O(k) - k range of numbers

def countingSort(arr):
    if not arr:
        return arr

    maxVal = max(arr)
    counts = [0] * (maxVal + 1)
    
    for num in arr:
        counts[num] += 1
    
    sortedArr = []
    for value, count in enumerate(counts):
            sortedArr.extend([value] * count)    
    return sortedArr
