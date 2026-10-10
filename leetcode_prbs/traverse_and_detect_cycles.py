#Problem: Find Cycle in a graph during a graph traversal.

def findCycle(graph):
    visited = set()
    path = set()

    def DFS(node):
        visited.add(node)
        path.add(node)
        for neighbor in graph[node]:
            if neighbor in path:
                return True
            if neighbor not in visited and DFS(neighbor):
                return True
        path.remove(node)
        return False

    for node in graph:
        if node not in visited and DFS(node):
                return True
        return False

def main():
    # A → B → C → A  Cycle
    graph1 = {'A': ['B'], 'B': ['C'], 'C': ['A']}
    # A → B → C
    graph2 = {'A': ['B'], 'B': ['C'], 'C': []}
    print (findCycle(graph1))
    print (findCycle(graph2))
main()
