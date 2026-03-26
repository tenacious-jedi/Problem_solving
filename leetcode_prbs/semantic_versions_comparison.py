# Problem Version number comparison 
# 165. Compare Version Numbers
#Given two version strings, version1 and version2, compare them. A version string consists of revisions separated by dots '.'. The value of the revision is its integer conversion ignoring leading zeros.To compare version strings, compare their revision values in left-to-right order. If one of the version strings has fewer revisions, treat the missing revision values as 0. Return the following: If version1 < version2, return -1. If version1 > version2, return 1. Otherwise, return 0.
#Approach - Split the strings on '.' and then add each of them to 2 queue, as you pop the left item, compare, while padding with 0 if one is shorter than the other.

import collections
from collections import deque
def compareVersions(str1, str2):
    if len(str1) == len(str2) ==0:
        return 0
    
    q1 = deque(int (v) for v in str1.split(".")) 
    q2 = deque(int (v) for v in str2.split("."))
    length = max(len(q1),len(q2))
    for i in range(0, length):
        num1= q1.popleft() if q1 else 0
        num2= q2.popleft() if q2 else 0
        if num1 > num2:
            return 1
        elif num2 > num1:
            return -1
    return 0


#Time complexity - O(n+m) where n and m are rhe lengths of the 2 strings.
#Space complexity is O(n+m

def main():
    # Testcase
    version1 = "1.0.2.9"
    version2 = "1.0.3.0"
    print (compareVersions(version1, version2))
main()
    
)
