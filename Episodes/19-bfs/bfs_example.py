from collections import deque


def bfs(graph, start):
    visited = [start]
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)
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
    print("BFS from A:", bfs(graph, "A"))

    # Edge cases
    print("start at a leaf (D):", bfs(graph, "D"))
    print("isolated node:", bfs({"X": []}, "X"))
