#489. Robot Room Cleaner (Hard)
#A robot cleaner is somewhere in a room modeled as a grid. Each cell is either open (1) or blocked (0). You can't see the grid, the robot's starting position, or which way it's facing. You can only control the robot through four API calls:
#move() tries to move forward one cell. It returns True if the cell ahead is open and the robot moved, or False if it's blocked, in which case the robot stays put.
#turnLeft() and turnRight() rotate the robot 90° in place.
#clean() cleans the cell the robot is on.
#Your task is to clean every cell the robot can reach.
#Things to know:
#The robot starts facing up, but you don't know its coordinates.
#Everything outside the grid counts as a wall.
#The starting cell is always open.

#Approach - Problem is simple once you grasp 2 things. First keeping record of relative positioning of robot, since the robot start position cud be anywhere in the grind. Next we need to go backtrack and DFS in a systematic direction (like in a tree where we go to the parent and respective children). So we mainly follow the clock wise direction which we set in our direction array and the point that the robot always turns right and proceeds.Once these rules are establieshed we just go back to our previous position everytime we hit an obstacle and backtrack and DFS again from there. 
# time complexity - O(n-m) n number of cells, m number of obstables.
# space complexity - O(n-m) 


def robotClean(robot):
    visited = set()
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    def goBack():
        robot.turnRight()
        robot.turnRight()
        robot.move()
        robot.turnRight()
        robot.turnRight()

    def DFS(row, col, direction):
        visited.add((row,col))
        robot.clean()
        for i in range(4):
            new_direction = (direction + i) % 4
            new_row = row + directions[new_direction][0]
            new_col = col + directions[new_direction][1]

            if (new_row, new_col) not in visited and robot.move():
                DFS(new_row, new_col, new_direction)
                goBack()
            robot.turnRight()
    DFS(0,0,0)
    return visited

