#Leetcode #317 Shirtest path to all buildings
#You have an m x n grid where each cell contains one of three values:
#0: Empty land that you can walk through freely
#1: A building that you cannot pass through
#2: An obstacle that you cannot pass through
#Your goal is to find the best location on an empty land (a cell with value 0) to build a house such that the total
# travel distance from this house to all buildings is minimized.
#Movement is restricted to four directions: up, down, left, and right (no diagonal movement).
#The total travel distance is calculated as the sum of the shortest path distances from your chosen location to each building in the grid. The distance between cells is measured using the Manhattan distance (number of steps needed when moving only horizontally or vertically).
#Return the minimum total travel distance if it's possible to find such a location that can reach all buildings. If no valid location exists (for example, if some buildings are unreachable from any empty land), return -1.
#Time comlpexity - O(B × m × n)
#Space complexity - O(m × n)

from collections import deque
from collections import deque

def shortestDistance(grid):
    rows, cols = len(grid), len(grid[0])
    totalBCount = 0
    totalDistance = [[0] * cols for _ in range(rows)]
    reachBuilding = [[0] * cols for _ in range(rows)]
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 1:
                totalBCount += 1

                visited = {(row, col)}
                queue = deque([(row, col, 0)])
                while queue:
                    r, c, dist = queue.popleft()
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        if (0 <= nr < rows and 0 <= nc < cols
                                and (nr, nc) not in visited
                                and grid[nr][nc] == 0):
                            visited.add((nr, nc))
                            totalDistance[nr][nc] += dist + 1
                            reachBuilding[nr][nc] += 1
                            queue.append((nr, nc, dist + 1))
    minDist = float('inf')
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 0 and reachBuilding[row][col] == totalBCount:
                minDist = min(minDist, totalDistance[row][col])

    return minDist if minDist != float('inf') else -1



def shortestDistance(grid):
    rows, cols = len(grid), len(grid[0])
    totalBCount = 0
    totalDistance = [[0] * cols for _ in range(rows)]
    reachBuilding = [[0] * cols for _ in range(rows)]
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 1:
                totalBCount += 1
                visited = {(row, col)}
                queue = deque([(row, col, 0)])

                while queue:
                    r, c, dist = queue.popleft()              # BFS, not DFS
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        if (0 <= nr < rows and 0 <= nc < cols
                                and (nr, nc) not in visited
                                and grid[nr][nc] == 0):       # check the neighbor
                            visited.add((nr, nc))
                            totalDistance[nr][nc] += dist + 1
                            reachBuilding[nr][nc] += 1
                            queue.append((nr, nc, dist + 1))  # push the neighbor

    minDist = float('inf')
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 0 and reachBuilding[row][col] == totalBCount:
                minDist = min(minDist, totalDistance[row][col])

    return minDist if minDist != float('inf') else -1

















