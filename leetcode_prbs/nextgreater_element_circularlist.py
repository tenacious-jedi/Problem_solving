# 503. Next Greater Element II
#Given a circular integer array nums (i.e., the next element of nums[nums.length - 1] is nums[0]), return the next greater number for every element in nums.
#The next greater number of a number x is the first greater number to its traversing-order next in the array, which means you could search circularly to find its next greater number. If it doesn't exist, return -1 for this number.
#Approach - the idea is to have 2 pointers one (j) starting at the index of 0 and iterting thru the length of the array , and second (i)iteratinf at index one more that j and wrapping around the length of the array until j. It is simple if you are aware of how to around an array without going out of bound.
#time complexity -O(n2)
#space complexity O(1)

def getNextGreater(arr):
    n= len(arr)
    start =0
    result = []
    for j in range(n):
        nextGreater = -1
        for i in range(1, n):
                if arr[(j + i) % n] > arr[j]:
                    nextGreater = arr[(j + i) % n]
                    #result.append(arr[(j + i) % n])
                    break
        result.append(nextGreater)
    return result


def main():
    arr=[4, 5, 2, 10, 8]
    print (getNextGreater(arr))

main()



