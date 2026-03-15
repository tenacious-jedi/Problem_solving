# Problem First Unique Character in a string
#387. First Unique Character in a String
#Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.
#Approach: consider two dicts one for char and frep other for characcter with count 1 and index. dicts in python 3.7 preserve the order so the first char key that appears once will be available.

import collections
def getUnique1(str1):
    count = collections.defaultdict(int)
    location = collections.defaultdict(int)
    for index, letter in enumerate(str1):
        count[letter] += 1
        if letter not in location:
            location[letter] = index
    for letter, num in count.items():
        if num == 1:
            return location[letter]
