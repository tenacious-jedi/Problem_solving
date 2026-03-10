#Problem Group Shifted Strings
# 249 Group Shifted strings
#Given a list of strings which contains only lowercase alphabets, group all strings that belong to the same shifting sequence.
#Example:
#Input: ["abc", "bcd", "acef", "xyz", "az", "ba", "a", "z"],
#Output:[ ["abc","bcd","xyz"], ["az","ba"], ["acef"], ["a","z"]]
#Approach :Imp function to remember here is the ord() function in python which takes in character and returns its unicode value. once you get the unicode value for each character of words in the array, calculate and build a hashmap with key with the unique unicode combination of the shift from char from position 0. eg.str acef is a->a is 0 a->c is 2 a->e is 4 and a->f is 5 hence build the hashmap with key as (0,2,4,5).To wrap around the letters, % 26 is used.
#time complexity = O(n*k)
#Space complexity = O(n*k)
import collections
import string

def getGroupedShiftedStrings(arr):
    count = collections.defaultdict(list)
    for word in arr:
        if not word:
            key = ()
        elif len(word) == 1:
            key = ("",)
        else:
            result = []
            for i in (range(len(word))):
                diff = (ord(word[i]) - ord(word[0])) % 26
                result.append(diff)
            print (f"result is {result}")
            key = tuple(result)
        count[key].append(word)
    print(count)
    return list(count.values())

def main():
    #Testcase 1
    arr = ["bcd", "acef", "xyz", "zab", "pqr", "az", "ba", "a", "z", "abc"]
    print (getGroupedShiftedStrings(arr))

main()
