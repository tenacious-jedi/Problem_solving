from collections import deque
#DFS traversal
#Time complexity: O(V+E) , V, E -vertices and edges
#Space complexity: O(V)

def dfs(graph, start):
    visited = set()
    stack = [start]
    result = []
    while stack:
        node = stack.pop()           
        if node not in visited:
            visited.add(node)
            result.append(node)
            for neighbor in graph.get(node,[]):
                if neighbor not in visited:
                    stack.append(neighbor)   
    return result
 
#BFS traversal
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    result = []
    while queue:
        node = queue.popleft()     
        result.append(node)

        for neighbor in graph.get(node,[]):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)   
    return result

def main():
    graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "E"],
    "D": ["B"],
    "E": ["C"]
}

    start = "A"
    print (bfs(graph, start))
main()
