#Leetcode 149. Max Points on a Line
#Given an array of points where points[i] = [xi, yi] represents a point on the X-Y plane, return the maximum number of points that lie on the same straight line.
#Input: points = [[1,1],[2,2],[3,3]]
#Output: 3

import collections
def getMaxPointsOnLine(points):
    result = 0
    if len(points) < 1 :
        return 0

    
    for i in range(len(points)):
        slopeCount = collections.defaultdict(int)
        for j in range(i+1, len(points)):
            slope = getSlope(points[i], points[j])
            slopeCount[slope] +=1
            result = max(slopeCount[slope], result)
    return result + 1


def getSlope(p1, p2):
    x1,y1 = p1
    x2, y2 =p2
    diffx = x1-x2
    diffy = y1 -y2
    if x1 -x2 ==0: 
        return (1,0)
    return (diffy/diffx)

   
def main():
    points = [[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]]
    print (getMaxPointsOnLine(points))

main()
