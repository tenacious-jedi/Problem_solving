#Leetcode 207. Course Schedule
#There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1. You are given an array prerequisites where prerequisites[i] = [ai, bi] indicates that you must take course bi first if you want to take course ai.
#For example, the pair [0, 1], indicates that to take course 0 you have to first take course 1.
#Return true if you can finish all courses. Otherwise, return false.

def canFinish(numCourses, prerequisites):
    graph = [[] for _ in range(numCourses)]
    for a, b in prerequisites:
        graph[a].append(b)
    
    visited = [0] * numCourses
    for start in range(numCourses):
        if visited[start] != 0:
            continue
        stack = [(start, False)]
        while stack:
            node, finished = stack.pop()
            if finished:                 
                visited[node] = 2
                continue
            if visited[node] != 0:       
                continue
            
            visited[node] = 1            
            stack.append((node, True))   

            for nxt in graph[node]:
                if visited[nxt] == 1:    
                    return False         
                if visited[nxt] == 0:
                    stack.append((nxt, False))
    return True

#recursive solution
def canFinish(numCourses, prerequisites):
    graph = [[] for _ in range(numCourses)]
    for a, b in prerequisites:
        graph[a].append(b)
    visited = set()   
    path = set()      

    def dfs(node):
        visited.add(node)
        path.add(node)
        for neighbor in graph[node]:
            if neighbor in path:      
                return True
            if neighbor not in visited and dfs(neighbor):
                return True
        path.remove(node)                 
        return False

    for course in range(numCourses):
        if course not in visited and dfs(course):
            return False                  
    return True                           




def main():         
    print(canFinish(2, [[1, 0], [0, 1]]))  
main()
