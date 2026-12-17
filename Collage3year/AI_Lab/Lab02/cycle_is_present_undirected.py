def has_cycle_dfs(graph, node, visited, parent):
    visited.add(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            if has_cycle_dfs(graph, neighbor, visited, node):
                return True
       
        elif neighbor != parent:
            return True

    return False

def check_cycle(graph):
    visited = set()
   
    for node in graph:
        if node not in visited:
            if has_cycle_dfs(graph, node, visited, -1):
                return True
    return False


graph_with_cycle = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1]
}


graph_without_cycle = {
    0: [1],
    1: [0, 2],
    2: [1]
}

print("Graph 1 has cycle:", check_cycle(graph_with_cycle))
print("Graph 2 has cycle:", check_cycle(graph_without_cycle))