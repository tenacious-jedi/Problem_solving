#787. Cheapest Flights Within K Stops
#There are n cities connected by some number of flights. You are given an array flights where flights[i] = [fromi, toi, pricei] indicates that there is a flight from city fromi to city toi with cost pricei. You are also given three integers src, dst, and k, return the cheapest price from src to dst with at most k stops. If there is no such route, return -1.
#Input: n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src = 0, dst = 3, k = 1, Output: 700 Note that the path through cities [0,1,2,3] is cheaper but is invalid because it uses 2 stops
#Time Complexity: O(E.k.log(V.k)), where E is the number of flights and V  is the number of cities.
#Space Complexity: O(V + E)

from collections import deque


def getcheapesWithKStops(n, flights, src, dst, k):
    adjacencyList = {i: [] for i in range(n)}
    for u, v, w in flights:
        adjacencyList[u].append((v, w))
    
    min_costs = [float('inf')] * n
    min_costs[src] = 0
    queue = deque([(src, 0)])
    stops = 0
    
    while queue and stops <= k:
        level_size = len(queue)
        for i in range(level_size):
            curr_city, curr_price = queue.popleft()
            for neighbor, price in adjacencyList[curr_city]:
                new_price = curr_price + price
                if new_price < min_costs[neighbor]:
                    min_costs[neighbor] = new_price
                    queue.append((neighbor, new_price))
        stops += 1
    
    cheapest_price = min_costs[dst]
    if cheapest_price == float('inf'):
        return -1
    else:
        return cheapest_price

def main():
    n = 4
    flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]
    src = 0 
    dst = 3
    k = 1
    print (getcheapesWithKStops(n, flights, src, dst, k))

main()
