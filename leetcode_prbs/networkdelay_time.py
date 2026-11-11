#743. Network Delay Time
#You are given a network of n nodes, labeled from 1 to n. You are also given times, a list of travel times as directed edges times[i] = (ui, vi, wi), 
#where ui is the source node, vi is the target node, and wi is the time it takes for a signal to travel from source to target. We will send a signal 
#from a given node k. Return the minimum time it takes for all the n nodes to receive the signal. If it is impossible for all the n nodes to receive the signal, return -1.
#Input: times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2
#Output: 2
#Approach : We recognize that this is a BFS traversal with a twist. We are looking for the minimum time for nodes to receive the signal, 
which means we are looking for the shortest path but through a lowest weight edge path. This is a classic Djikstra's problem where we use a BFS traversal, 
but need a minheap to pop the root of the minheap to build that shortest or minimum path from source to target node.
# eg,[[2,1,1],[2,3,1],[3,4,1], [2,5,10], [3,5,2]], n = 5, k = 2 => 3
#Time complexity:O(E log E)
#Space Complexity:O(V+E)




import collections
import heapq

def getShortestTime(times, n, k):
    visited = set()
    result =0
    minHeap= [(0,k)]
    graph = collections.defaultdict(list)
    for source, target, weight in times:
        graph[source].append((target, weight))

    while minHeap:
        time, node = heapq.heappop(minHeap)

        if node not in visited:
            visited.add(node)
            result = max(result, time)
            for neighbor, weight in graph[node]:
                if neighbor not in visited:
                    heapq.heappush(minHeap, (time + weight, neighbor))
    return result if len(visited) == n else -1


def main():
    #print(getShortestTime([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4,2))                       
    print(getShortestTime([[2,1,1],[2,3,1],[3,4,1], [2,5,10], [3,5,2]], 5, 2)) 
main()

