#Leetcode  688. Knight Probability in Chessboard
#On an n x n chessboard, a knight starts at the cell (row, column) and attempts to make exactly k moves. The rows and columns are 0-indexed, so the top-left cell is (0, 0), and the bottom-right cell is (n - 1, n - 1).
#A chess knight has eight possible moves it can make, as illustrated below. Each move is two cells in a cardinal direction, then one cell in an orthogonal direction.
#Each time the knight is to move, it chooses one of eight possible moves uniformly at random (even if the piece would go off the chessboard) and moves there.
#The knight continues moving until it has made exactly k moves or has moved off the chessboard.
#Return the probability that the knight remains on the board after it has stopped moving.
#Example 1:
#Input: n = 3, k = 2, row = 0, column = 0
#Output: 0.06250
#Explanation: There are two moves (to (1,2), (2,1)) that will keep the knight on the board.
#From each of those positions, there are also two moves that will keep the knight on the board.
#The total probability the knight stays on the board is 0.0625.
#Approach = #Being a chess player myself and teaching my son chess, this was a fun problem to take on.  So here's what I was thinking. Instead of following every path the knight could take, I just track the probability of it being on#each cell after each move. So for any cell, I ask,  which cells could the knight have come from?So I let dp[m][i][j] be the probability that it's on cell (i, j) after m moves. When I start, the knight's cell is 1 and everything else# is 0. Then for each move, I go through every cell, add up the probabilities of the cells that co#uld reach it, and divide by 8, since each move has a 1 in 8 chance. If a previous cell is off the board, I skip it, because once the
# knight leaves it can't come back.

def knightProbability(n: int, k: int, row: int, column: int) -> float:
    directions = [(1, 2), (1, -2), (-1, 2), (-1, -2),
                  (2, 1), (2, -1), (-2, 1), (-2, -1)]

    dp = [[[0] * n for _ in range(n)] for _ in range(k + 1)]
    dp[0][row][column] = 1

    for moves in range(1, k + 1):
        for i in range(n):
            for j in range(n):
                for direction in directions:
                    prev_i, prev_j = i - direction[0], j - direction[1]
                    if 0 <= prev_i < n and 0 <= prev_j < n:
                        dp[moves][i][j] += dp[moves - 1][prev_i][prev_j]
                dp[moves][i][j] /= 8

    total_probability = sum(
        dp[k][i][j]
        for i in range(n)
        for j in range(n)
    )
    return total_probability


