#Leetcode 1514. Path with Maximum Probability
#You are given an undirected weighted graph of n nodes (0-indexed), represented by an edge list where edges[i] = [a, b] is an undirected edge connecting the nodes a and b with a probability of success of traversing that edge succProb[i]. Given two nodes start and end, find the path with the maximum probability of success to go from start to end and return its success probability. If there is no path from start to end, return 0. Your answer will be accepted if it differs from the correct answer by at most 1e-5.
#Example 1:
#Input: n = 3, edges = [[0,1],[1,2],[0,2]], succProb = [0.5,0.5,0.2], start = 0, end = 2 Output: 0.25000 
#Explanation: There are two paths from start to end, one having a probability of success = 0.2 and the other has 0.5 * 0.5 = 0.25
#Approach - the dikshtra alg with a max heap, since we are looking the max prob of success, will be the approach we will be taking here.

import heapq
from collections import defaultdict
from typing import List

def maxProbability(n, edges, succProb, start, end):
        adj = defaultdict(list)
        for (n1, n2), wt in zip(edges, succProb):
            adj[n1].append((n2, wt))
            adj[n2].append((n1, wt))
        best = [0.0] * n
        best[start] = 1.0
        heap = [(-1.0, start)]
        while heap:
            neg_prob, cur = heapq.heappop(heap)
            pr = -neg_prob
            if cur == end:
                return pr
            if pr < best[cur]:
                continue
            for nbr, wt in adj[cur]:
                new_pr = pr * wt
                if new_pr > best[nbr]:
                    best[nbr] = new_pr
                    heapq.heappush(heap, (-new_pr, nbr))
        return 0.0

