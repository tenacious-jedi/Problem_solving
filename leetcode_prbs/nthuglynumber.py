import heapq

def nthUglyNumber(n):
    heap = [1]
    seen = {1}
    factors = [2, 3, 5]
    currentUgly = 1

    for _ in range(n):
        currentUgly = heapq.heappop(heap)
        for f in factors:
            newUgly = currentUgly * f
            if newUgly not in seen:
                seen.add(newUgly)
                heapq.heappush(heap, newUgly)            
    return currentUgly
