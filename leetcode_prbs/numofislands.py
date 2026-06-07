
#200. Number of Islands
#Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.
#An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.
#Example 1:
#Input: grid = [
#  ["1","1","1","1","0"],
#  ["1","1","0","1","0"],
#  ["1","1","0","0","0"],
#  ["0","0","0","0","0"]
#]
#Output: 1
#Approach: using dfs for finding all paths once a 1 is encountered.
#Time complexity: O(mn) , m-# of rows and #-number of columns
#Space complexity: O(mn)

def getNumberOfIslands(arr):
    number_of_islands = 0
    if len(arr) == 0:
        return 0
    for i in range(len(arr)):
        for j in range(len(arr[i])):        
            if arr[i][j] == "1":            
                number_of_islands += dfs(arr, i, j)
    return number_of_islands

def dfs(arr1, i, j):
    if (i < 0 or i >= len(arr1)):
        return 0
    if (j < 0 or j >= len(arr1[i])):
        return 0
    if arr1[i][j] == "0":                   
        return 0
    arr1[i][j] = "0"                        
    dfs(arr1, i+1, j)
    dfs(arr1, i-1, j)
    dfs(arr1, i, j+1)
    dfs(arr1, i, j-1)
    return 1

def main():
    arr = [
        ["1","1","1","1","0"],
        ["1","1","0","1","0"],
        ["1","1","0","0","0"],
        ["0","0","0","0","0"]
    ]
    print(getNumberOfIslands(arr)) 

main()
