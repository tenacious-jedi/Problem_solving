# 3913. Sort Vowels by Frequency
#You are given a string s consisting of lowercase English characters.
#Rearrange only the vowels in the string so that they appear in non-increasing order of their frequency.If multiple vowels have the same frequency, order them by the position of their first occurrence in s. Return the modified string. Vowels are 'a', 'e', 'i', 'o', and 'u'.The frequency of a letter is the number of times it occurs in the string.
#Approach

import collections
def sortVowelsByFrequency(arr):
    vowels = "aeiou"
    result = []
    vowel_indices =[]
    final_result = list(arr)
    count = collections.defaultdict(int)
    charcount = collections.defaultdict(list)
    for index, letter in enumerate(arr):
        if letter in vowels:
            count[letter] +=1
            charcount[letter].append(index)
            result.append(letter)
            vowel_indices.append(index)
    print (count, charcount, result)
    result.sort(key=lambda x: (-count[x], charcount[x][0]))
    
    for idx, original_index in enumerate(vowel_indices):
        final_result[original_index] = result[idx]    
    return "".join(final_result)

def main():
    print (sortVowelsByFrequency("leetcode"))
    print (sortVowelsByFrequency("nutellanutsicecream"))
    print (sortVowelsByFrequency("minionsmum"))

main()
