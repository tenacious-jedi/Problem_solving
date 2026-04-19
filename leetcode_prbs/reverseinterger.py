#Reverse Integer
# Leetcode#7 
#Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value to go outside the signed 32-bit integer range [-231, 231 - 1], then return 0.
#Assume the environment does not allow you to store 64-bit integers (signed or unsigned).
#Example 1:
#Input: x = 123
#Output: 321
#Approach : using a 2 pointer approach for left and right pointers pointing to the first and last element of an array of integers the original num, swap left and right.
# You need to make provisions if number is signed.
def  reverseInteger(num):
    sign = -1 if num < 0 else 1
    num = abs(num)
    digits = [int(d) for d in str(num)]
    right = len(digits) - 1

    for left in range(len(digits) // 2):
        digits[left], digits[right] = digits[right], digits[left]
        right -= 1

    res = int("".join(map(str, digits))) * sign
    if res < -2**31 or res > 2**31 - 1:
        return 0
    return res

