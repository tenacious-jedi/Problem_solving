# Problem Subarray of max Sum
#3. Longest Substring Without Repeating Characters
#Given a string s, find the length of the longest substring without duplicate characters.

#Approach - Use the sliding wondpw algorithm increment right pointer as we iterate thru the array and advancing left, if the window is deemed invalid as it contains duplicates. if you need to return the longest string you can put it in a result array, and keep poping elements at index 0 to advance the window if we encounter duplicates. However this could slow it down, since we are performing a pop operation for extremely large strings inside a loop.

def findLongestSubArray(arr):
    currentLen =0
    maxLen =0
    left =0
    result =[]
    seen = set()
    for right in range(len(arr)):
        while arr[right] in seen:
            seen.remove(arr[left])
            currentLen -=1
            result.pop(0)
            left +=1
        seen.add(arr[right])
        currentLen = right -left +1
        result.append(arr[right])
        maxLen = max(currentLen, maxLen)
    return maxLen


#As mentioned above having the pop(0) method would considerably increase the time complexity for very large strings, since it is inside the loop.
#To get rid of it, we will just keep a note of the start index of the best longest non-repeated string.

def findLongestSubArray2(arr):
    currentLen =0
    maxLen =0
    left =0
    seen = set()
    startLongestIndex=left

    for right in range(len(arr)):
        while arr[right] in seen:
            seen.remove(arr[left])
            currentLen -=1
            left +=1
        seen.add(arr[right])
        currentLen = right -left +1
        
        if currentLen > maxLen:
            maxLen = currentLen
            startLongestIndex = left        
    print (f'longest string is :{arr[startLongestIndex : startLongestIndex+maxLen]}')
    return maxLen

def main():
    #Testcase 
    print (findLongestSubArray("bbbbb")
    print (findLongestSubArray2("abababcdebabcb")))
main()
