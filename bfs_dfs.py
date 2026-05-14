graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}


visited = []
queu = []

def bfs(graph, visited, node):
    visited.append(node)
    queu.append(node)
    
    while queu:
        s = queu.pop(0)
        print(s, end='  ')

        for neibours in graph[s]:
            if neibours not in visited:
                visited.append(neibours) 
                queu.append(neibours)   

#print("/n ")
bfs(graph, visited, "A")
print("\n ------------------------")

visit =set()

def dfs(graph, visit, node):
    

    if node not in visit:
        visit.add(node)
        print(node, end="  ")

        for i in graph[node]:
            dfs(graph, visit, i)

dfs(graph, visit, "A")