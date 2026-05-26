# Leetcode 802. Find Eventual Safe States
#There is a directed graph of n nodes with each node labeled from 0 to n - 1. The graph is represented by a 0-indexed 2D integer array graph where graph[i] is an integer array of nodes adjacent to node i, meaning there is an edge from node i to each node in graph[i].
#A node is a terminal node if there are no outgoing edges. A node is a safe node if every possible path starting from that node leads to a terminal node (or another safe node).
#Return an array containing all the safe nodes of the graph. The answer should be sorted in ascending order.
#Approach - Initial thoughts, scanning the adjacency list, meaning looking for who points to "5" or "6" in the example, which means scanning every adjacency list looking for a 5 or 6 in dict vals. 
# Instead of scanning the entire adjacency list like above which is goign to be expensive, leading to looping in the adjacency list, if we build the reverse graph upfront, like adjacency_list[5] directly gives you [2, 4], this is the idea, I'm building on. Below is the solution.
#Time: O(V + E + V log V) (including sort)
#Space: O(V + E)

import collections
def getSafeNodes(graph):
    result = []
    adjacency_list = collections.defaultdict(list) 
    out_nodes = [0] * len(graph)
    
    for node_index in range(len(graph)):
        out_nodes[node_index] = len(graph[node_index])
        for neighbor in graph[node_index]:
            adjacency_list[neighbor].append(node_index)
    empty_keys = collections.deque([k for k in range(len(graph)) if out_nodes[k] == 0])
    
    print (out_nodes)
    while empty_keys:
        k = empty_keys.popleft()
        result.append(k)
        for predecessor in adjacency_list[k]:
            out_nodes[predecessor] -= 1
            if out_nodes[predecessor] == 0:
                empty_keys.append(predecessor)
    result.sort()
    return result

def main():
    #Testcase
    graph = [[1,2],[2,3],[5],[0],[5],[],[]]
    print(getSafeNodes(graph))
main()

