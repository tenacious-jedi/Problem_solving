'''
3839. Number of Prefix Connected Groups
Medium
You are given an array of strings words and an integer k.
Two words a and b at distinct indices are prefix-connected if a[0..k-1] == b[0..k-1].
A connected group is a set of words such that each pair of words is prefix-connected.
Return the number of connected groups that contain at least two words, formed from the given words.
Note:
Words with length less than k cannot join any group and are ignored.
Duplicate strings are treated as separate words.
 
Example 1:
Input: words = ["apple","apply","banana","bandit"], k = 2
Output: 2
Explanation:
Words sharing the same first k = 2 letters are grouped together:
words[0] = "apple" and words[1] = "apply" share prefix "ap".
words[2] = "banana" and words[3] = "bandit" share prefix "ba".
Thus, there are 2 connected groups, each containing at least two words.

Example 2:
Input: words = ["car","cat","cartoon"], k = 3
Output: 1
Explanation:
Words are evaluated for a prefix of length k = 3:
words[0] = "car" and words[2] = "cartoon" share prefix "car".
words[1] = "cat" does not share a 3-length prefix with any other word.
Thus, there is 1 connected group.
Approach: Construct a hashmap of words with key as the prefix of length k, using the slice operator. Iterate thru the dictionary to get all key whose values list length is atleast >=2, as we need atleast 2 words in a group.
Time complexity = O(n.k)
Space complexity = O(n.k)
'''
import collections
def getConnectedGroups(arr,k):
    result = []
    count = collections.defaultdict(list)
    for word in arr:
        count[word[:k]].append(word)
        print (count)
    result = [key for key, val in count.items() if len(val) >= 2]
    print (f'result is {result}')
    return len(result)

def main():
    #Test case1
    arr=["apple","apply","appetizer","banana", "bandit", "car"]
    k = 2
    print (getConnectedGroups(arr,k))
main()
