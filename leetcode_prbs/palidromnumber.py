#Leetcode #9. Palindrome Number
#Given an integer x, return true if x is a palindrome, and false otherwise.
#Example 1: Input: x = 121 Output: true
#Explanation: 121 reads as 121 from left to right and from right to left.
# Time Complexity- O(n)
# Space Complexity - O(1)
import string
def checkPalindromeNumber(num):
    if num < 0: 
        return False
    digits = [int(number) for number in str(num)]    
    right = len(digits) -1
    for left in range(len(digits)//2):
        if digits[left] != digits[right]:
            return False
        right -=1
    return True

def main():
    #Testcases
    num = -123
    num1 = 188898881
    print (checkPalindromeNumber(num))
main()
