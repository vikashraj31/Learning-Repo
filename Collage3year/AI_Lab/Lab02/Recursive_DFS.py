def dfs(graph, node, visited):
   
    visited.add(node)
    print(node, end=" ")

   
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)


graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0],
    3: [1],
    4: [1]
}

visited = set()
print("Recursive DFS starting from node 0:")
dfs(graph, 0, visited)