# You are given an array of strings comparisons, where each string represents a comparison relationship between two variables in the format "x > y" or "x < y".Each variable name consists of one or more lowercase English letters (e.g., "a", "b", "var1"), and operators are surrounded by optional whitespace. Return true if it is possible to assign real numerical values to all variables such that every comparison in the list holds true simultaneously, or false otherwise.
#Examples
#Example 1
# Input: comparisons = ["a > b", "b > c"]
#    • Output: true
#    • Explanation: You can assign a = 3, b = 2, c = 1. All inequalities are satisfied.
#Example 2ve 
#    • Input: comparisons = ["a > b", "b > c", "c > a"]
#    • Output: false
#    • Explanation: From the first two comparisons, a > c. This contradicts the third comparison c > a
# Approah - This was an interesting very open ended question I came across. Input could be constructed in any order, no restrictions.
 It threw my off as one of of parsing and comparsion checks problem. On looking closer I sensed it was a directed graph problem 
and the intuition I was building was if we take variables as nodes and the operator between them represented as an edge, 
eg we have for a > b,  '>' as edge  goign from a -> b and other comparion in the same array saying b > a drawn as  from b-> a,
we have a contracdiction, namely a cycle. It comes down to finding a cycle in a graph using DFS to rule out a false comparison. 
#Time complexity - O(V + E)
#Space complexity - O(V + E)
  
import collections

def getComparaisonResult(input):
    graph = collections.defaultdict(list)
    for left, operator, right in input:
        if operator == '>':
            graph[left].append(right)      
        else:  # '<'
            graph[right].append(left)      
    visited = set()
    path = set()

    def dfs(node):
        visited.add(node)
        path.add(node)
        for neighbor in graph[node]:
            if neighbor in path:
                return True
            if neighbor not in visited and dfs(neighbor):
                return True
        path.remove(node)
        return False

    for node in list(graph):
        if node not in visited and dfs(node):
            return False      
    return True               

def main():
    print(getComparisonResult([('a', '>', 'b'), ('b', '>', 'a')]))
    print(getComparisonResult([('a', '>', 'b'), ('b', '<', 'a'), ('c', '<', 'b')]))

main()
