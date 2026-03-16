# Problem Subarray of max Sum
#2461. Maximum Sum of Distinct Subarrays With Length K
#You are given an integer array nums and an integer k. Find the maximum subarray sum of all the subarrays of nums that meet the following conditions:
#The length of the subarray is k, and All the elements of the subarray are distinct.Return the maximum subarray sum of all the subarrays that meet the conditions. If no subarray meets the conditions, return 0.
#Approach - Use the sliding wondpw algorithm increment right pointer as we iterate thru the array and advancing left if the window on 2 conditions- window deemed invalid as it contains duplicates(we need distinct array elements)  or the window length (r+l-1) exceeds k.
#time Complexity: O(n)
#space complexity: O(n)
def getMaxSubarrayLength(arr,k):
    left =0
    currentSum =0
    maxSum =0
    seen =set()
    for right in range(len(arr)):
        print (seen)
        while arr[right] in seen:
            seen.remove(arr[left])
            currentSum -= arr[left]
            left +=1
        seen.add(arr[right])
        currentSum += arr[right]
        if (right - left +1) > k:
            seen.remove(arr[left])
            currentSum -= arr[left]
            left +=1
        if (right - left + 1) == k:
            maxSum = max(currentSum, maxSum)
    return maxSum

def main():
    #Testcase 
    arr = [10, -5, 3, 2, 4, -3, 2, 4]
    print (getMaxSubarrayLength(arr, 3))
main()

