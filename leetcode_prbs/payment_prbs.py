#1475. Final Prices With a Special Discount in a Shop
#You are given an integer array prices where prices[i] is the price of the ith item in a shop.
#There is a special discount for items in the shop. If you buy the ith item, then you will receive a discount equivalent to prices[j] where j is the minimum index such that j > i and prices[j] <= prices[i]. Otherwise, you will not receive any discount at all.
#Return an integer array answer where answer[i] is the final price you will pay for the ith item of the shop, considering the special discount.
#Input: prices = [8,4,6,2,3]
#Output: [4,2,4,2,3]
#Explanation: 
#For item 0 with price[0]=8 you will receive a discount equivalent to prices[1]=4, therefore, the final price you will pay is 8 - 4 = 4.
#For item 1 with price[1]=4 you will receive a discount equivalent to prices[3]=2, therefore, the final price you will pay is 4 - 2 = 2.
#For item 2 with price[2]=6 you will receive a discount equivalent to prices[3]=2, therefore, the final price you will pay is 6 - 2 = 4.
#For items 3 and 4 you will not receive any discount at all.
#Approach - Idea is to keep comparing the adjacent values in the array j does not reach the end of array, while we 

def getDiscountedPrice(arr):
    result = []
    for i in range(len(arr)):
        j = i + 1
        while j < len(arr) and arr[j] > arr[i]:
            j += 1
        if j < len(arr):
            result.append(arr[i] - arr[j])
        else:
            result.append(arr[i])
    return result


#1544. Make The String Great
#Given a string s of lower and upper case English letters.
#A good string is a string which doesn't have two adjacent characters s[i] and s[i + 1] where: 0 <= i <= s.length - 2
#s[i] is a lower-case letter and s[i + 1] is the same letter but in upper-case or vice-versa.
#To make the string good, you can choose two adjacent characters that make the string bad and remove them. You can keep doing this until the string becomes good.
#Return the string after making it good. The answer is guaranteed to be unique under the given constraints

def makeGood(s):
        stack = []
        for ch in s:
            if stack and abs(ord(stack[-1]) - ord(ch)) == 32:
                stack.pop()
            else:
                stack.append(ch)
        return "".join(stack)
        
def main():
    prices = [8,4,6,2,3]
    s = "leEeetcode"
    print (getDiscountedPrice(prices))
    print (makeGood(s))

main()
