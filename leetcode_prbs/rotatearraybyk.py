#Problem rotate array by k counts
# 189. Rotate Array
#Given an integer array nums, rotate the array to the right by k steps, where k is non-negative.
#Approach: Using slice operator trick to iterate from -k which brings the kth element from the end of array and position it to the start.
import collections

def rotateArrayRight(arr, k):
    result =[]
    if k <1:
        return arr
    k = k% len(arr)
    result = arr[-k:] + arr[:-k]
    return result



def rotateArrayLeft(arr, k):
    result =[]
    if k <1:
        return arr
    k = k% len(arr)
    result = arr[k:] + arr[:k]
    return result
