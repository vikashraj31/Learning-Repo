def find_all_paths(graph, start, end, path=None):
    if path is None:
        path = []
    
    
    path = path + [start]

    if start == end:
        print(" -> ".join(path))
        return

   
    if start not in graph:
        return

    
    for neighbor in graph[start]:
        if neighbor not in path:
            find_all_paths(graph, neighbor, end, path)


graph = {
    'A': ['B', 'C'],
    'B': ['C', 'D'],
    'C': ['D'],
    'D': []
}

print("All paths from A to D:")
find_all_paths(graph, 'A', 'D')