#You are given an m x n grid where each cell can have one of three values:

#0 representing an empty cell,
#1 representing a fresh orange, or
#2 representing a rotten orange.
#Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.
#Return the minimum number of minutes that must elapse until no cell has a fresh orange. If this is impossible, retu#rn -1.

from collections import deque

def orangesRotting(grid):
    m, n = len(grid), len(grid[0])
    q = deque()
    fresh = 0

    for row in range(m):
        for col in range(n):
            if grid[row][col] == 2:
                q.append((row, col))
            elif grid[row][col] == 1:
                fresh += 1
    minutes = 0
    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while q and fresh > 0:
        for _ in range(len(q)):
            row, col = q.popleft()
            for d_row, d_col in dirs:
                new_row, new_col = row + d_row, col + d_col
                if 0 <= new_row < m and 0 <= new_col < n and grid[new_row][new_col] == 1:
                    grid[new_row][new_col] = 2
                    fresh -= 1
                    q.append((new_row, new_col))
        minutes += 1
    return minutes if fresh == 0 else -1
