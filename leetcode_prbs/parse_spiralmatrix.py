#54. Spiral Matrix
#Given an m x n matrix, return all elements of the matrix in spiral order.
#Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
#Output: [1,2,3,6,9,8,7,4,5]

def getSpiralMatrix(arr):
    result =[]
    if len(arr) == 0:
        return 
    top = 0
    bottom = len(arr)-1
    left = 0
    right = len(arr[0]) -1
    while (top <= bottom and left <= right):
        #right
        for col in range(left, right +1):
            result.append(arr[top][col])
        top +=1
        #down
        for row in range(top,bottom+1):
            result.append(arr[row][right])
        right -=1
        #left
        for col in range(right,left-1, -1):
            result.append(arr[bottom][col])
        bottom -=1
        #down
        for row in range(bottom, top-1, -1):
            result.append(arr[row][left])     
        left +=1
    return result

def main():
    matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
    print (getSpiralMatrix(matrix))

main()
