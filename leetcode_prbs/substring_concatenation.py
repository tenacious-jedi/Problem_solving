#Leetcode30. Substring with Concatenation of All Words
#You are given a string s and an array of strings words. All the strings of words are of the same length.
#A concatenated string is a string that exactly contains all the strings of any permutation of words concatenated.
#For example, if words = ["ab","cd","ef"], then "abcdef", "abefcd", "cdabef", "cdefab", "efabcd", and "efcdab" are all concatenated strings. "acdbef" is not a concatenated string because it is not the concatenation of any permutation of words.
#Return an array of the starting indices of all the concatenated substrings in s. You can return the answer in any order.
#Example 1:
#Input: s = "barfoothefoobarman", words = ["foo","bar"]
#Output: [0,9]
#Time complexity - O(n)
#Space complexity - O(k) k is # of concatenated words to be found in the array
import collections

def findSubstring(s, words):
    if not s or not words:
        return []

    word_length = len(words[0])      
    k = len(words)          
    window_size = word_length * k          
    n = len(s)
    num = collections.defaultdict(int)
    for word in words:
        num[word] += 1
    result = []
    for offset in range(word_length):
        left = offset
        count = 0                        
        seen = collections.defaultdict(int)          

        for right in range(offset, n - word_length + 1, word_length):
            word = s[right:right + word_length]

            if word in num:
                seen[word] += 1
                count += 1
                while seen[word] > num[word]:
                    left_word = s[left:left + word_length]
                    seen[left_word] -= 1
                    count -= 1
                    left += word_length
                if count == k:
                    result.append(left)
                    
                    left_word = s[left:left + word_length]
                    seen[left_word] -= 1
                    count -= 1
                    left += word_length
            else:
                seen.clear()
                count = 0
                left = right + word_length
    return result

def main():
    s = "barfoofoobarthefoobarman"
    words = ["bar","foo","the"]
    print (findSubstring(s, words) )

main()
