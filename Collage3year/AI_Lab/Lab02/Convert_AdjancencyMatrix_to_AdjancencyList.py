from collections import deque


def matrix_to_list(matrix):
    adj_list = {}
    n = len(matrix)
    for i in range(n):
        adj_list[i] = []
        for j in range(n):
            if matrix[i][j] == 1:
                adj_list[i].append(j)
    return adj_list


def dfs(adj_list, node, visited):
    visited.add(node)
    print(node, end=" ")
    for neighbor in adj_list[node]:
        if neighbor not in visited:
            dfs(adj_list, neighbor, visited)


def bfs(adj_list, start):
    visited = set([start])
    queue = deque([start])

    while queue:
        node = queue.popleft()
        print(node, end=" ")
        for neighbor in adj_list[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


adj_matrix = [
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 1, 1, 0]
]


adj_list = matrix_to_list(adj_matrix)
print("Adjacency List:", adj_list)


print("DFS:", end=" ")
dfs(adj_list, 0, set())


print("\nBFS:", end=" ")
bfs(adj_list, 0)