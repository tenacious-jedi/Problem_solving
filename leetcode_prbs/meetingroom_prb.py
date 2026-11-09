#Meeting Rooms (252)
#You’re given a list of meeting times, each as [start, end]. Decide whether one person can attend all of them, meaning no two meetings overlap.
##Output: False

def canAttendMeetings(arr):
    sortedArray = sorted(arr, key=lambda x: x[0])
    for i in range(len(sortedArray) - 1):
        prevEndTime = sortedArray[i][1]          
        currentTime = sortedArray[i + 1][0]      
        if prevEndTime > currentTime:            
            return False
    return True

def main():
    arr1 = [[20, 30], [5, 10], [15, 20]]
    print(canAttendMeetings(arr1))    

main()
