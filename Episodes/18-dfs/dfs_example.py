def dfs(graph, node, visited=None):
    if visited is None:
        visited = []
    visited.append(node)
    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)
    return visited


if __name__ == "__main__":
    #   A --- B --- D
    #   |     |
    #   C --- E --- F
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "E"],
        "D": ["B"],
        "E": ["B", "C", "F"],
        "F": ["E"],
    }
    print("DFS from A:", dfs(graph, "A"))

    # Edge cases
    print("start at a leaf (D):", dfs(graph, "D"))
    print("isolated node:", dfs({"X": []}, "X"))
