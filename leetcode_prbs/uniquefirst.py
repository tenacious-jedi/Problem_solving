# Problem First Unique Character in a string
#387. First Unique Character in a String
#Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.
def getUnique1(str1):
    count = collections.defaultdict(int)
    location = collections.defaultdict(int)
    for index, letter in enumerate(str1):
        count[letter] += 1
        
        if letter not in location:
            location[letter] = index
    for letter, c in count.items():
        if c == 1:
            return location[letter]
            
    return -1
