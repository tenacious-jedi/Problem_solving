#Leetcode 4106. Find Mismatched Segments Between Two Strings
#You are given two strings s1 and s2 of the same length.
#A mismatched segment is a maximal contiguous range of indices where the characters of s1 and s2 differ at every index.
#Return a 2D array containing [sub1, sub2] for each mismatched segment, where sub1 and sub2 are the corresponding substrings from s1 and s2, respectively. Return the segments in increasing order of their starting indices. If there are no mismatched segments, return an empty array.
#Example 1:
#Input: s1 = "earth", s2 = "empty"
#Output: [["ar","mp"],["h","y"]]
#Explanation:
#The characters at indices 1 and 2 differ, forming the mismatched segment ["ar","mp"].
#The characters at index 4 differ, forming the mismatched segment ["h","y"].
#
#Approach - The most intuitive way is to maintain a left and right pointer. Left scans and iterates over the strings forward, skipping positions where the characters match. When left lands on a mismatch, right take on and the mismatch block begins and keeps iteratin while  the characters keep different.
#Time Complexity- O(n)
#Space Complexity - O(n)

def findMismatchedSegments(s1, s2):
    result = []
    n = len(s1)
    left = 0
    while left < n:
        if s1[left] == s2[left]:          
            left += 1
            continue
        right = left                      
        while right < n and s1[right] != s2[right]:
            right += 1                    
        result.append([s1[left:right], s2[left:right]])
        left = right                      
    return result

def main():
    s1, s2 = "earth", "empty"
    print(findMismatchedSegments("earth", "empty"))   
    
main()

