def depth_limited_dfs(graph, node, limit, visited=None):
    if visited is None:
        visited = set()

    # Mark and print current node
    visited.add(node)
    print(f"Visited: {node} (remaining depth limit: {limit})")

    # Stop if we hit the depth limit
    if limit <= 0:
        return

    # Explore neighbors with limit reduced by 1
    for neighbor in graph.get(node, []):
        if neighbor not in visited:
            depth_limited_dfs(graph, neighbor, limit - 1, visited)

# Example graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': ['G'],
    'E': [],
    'F': [],
    'G': []
}

print("DFS with fixed depth limit = 2:")
depth_limited_dfs(graph, 'A', limit=2)