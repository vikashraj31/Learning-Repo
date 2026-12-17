def iterative_dfs(graph):
    visited = set()

    
    for start_node in graph:
        if start_node not in visited:
            stack = [start_node]
            
            while stack:
                node = stack.pop()
                
                if node not in visited:
                    visited.add(node)
                    print(node, end=" ")
                    
                    
                    for neighbor in reversed(graph.get(node, [])):
                        if neighbor not in visited:
                            stack.append(neighbor)


graph = {
    'a': ['b'],
    'b': ['a', 'c'],
    'c': ['b', 'd'],
    'e': ['f']
}

print("Iterative DFS traversal:")
iterative_dfs(graph)