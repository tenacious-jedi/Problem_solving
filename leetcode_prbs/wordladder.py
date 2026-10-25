#Word ladder
#127. Word Ladder
#A transformation sequence from word beginWord to word endWord using a dictionary wordList is a sequence of words beginWord -> s1 -> s2 -> ... -> sk such that:
#Every adjacent pair of words differs by a single letter.
#Every si for 1 <= i <= k is in wordList. Note that beginWord does not need to be in wordList.
#Given two words, beginWord and endWord, and a dictionary wordList, return the number of words in the shortest transformation sequence from beginWord to endWord, or 0 if no such sequence exists.
#Approach - Since the shortest transformation order is required, we lean into a shortest path alg which uses a BFS. start with a pattern map of the entire wordlist array. With the start word as root of the graph perform a BFS where we creat a pattern map of words which are off by one letter.
#Time Complexity - O(n.  26 .m) n words, m letters 
#SpaceComplexity - O(n.m)
 
import collections
from collections import deque

def createMap(arr):
    count = collections.defaultdict(list)
    for word in arr:
        for i in range(len(word)):
            pattern = word[:i] +"*"+ word[i+1:]
            count[pattern].append(word)
    return count

def wordLadder(arr, start, end):
    if len(start) ==0 or len(end) ==0:
        return []
    patternHash = createMap(arr)
    queue = deque ([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]
        if current == end:
            return path
        for i in range(len(current)):
            newmap= current[:i] +"*"+ current[i+1:]
            for neighbor in patternHash.get(newmap,[]):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(path + [neighbor])
    return []

def main():
    #Test cases
    #arr = ["hot", "dot", "dog", "lot", "log", "cog", 'fog', "fat", "pot"]
    arr = ["cold", "cord", "core", "care", "dare", "word", "wore", "more", "mare", "warm", "worm", "ward", "hard", "harm", "hold", "hole", "mole", "mold"]
    start, end = "cat", "cog"
    #print (createMap(arr))
    print (wordLadder(arr, "cold","warm"))
main()
