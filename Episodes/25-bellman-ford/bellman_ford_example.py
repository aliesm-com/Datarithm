def bellman_ford(vertices, edges, source):
    dist = {v: float("inf") for v in vertices}
    dist[source] = 0
    for _ in range(len(vertices) - 1):
        for u, v, weight in edges:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
    for u, v, weight in edges:
        if dist[u] + weight < dist[v]:
            raise ValueError("graph has a negative cycle")
    return dist


if __name__ == "__main__":
    vertices = ["S", "A", "B", "C", "D"]
    edges = [("S", "A", 6), ("S", "B", 7), ("A", "C", 5), ("A", "D", -4),
             ("B", "C", -3), ("B", "D", 9), ("C", "A", -2), ("D", "C", 7)]
    print("distances from S:", bellman_ford(vertices, edges, "S"))

    # Edge case: negative cycle A -> B -> A
    try:
        bellman_ford(["S", "A", "B"], [("S", "A", 1), ("A", "B", 2), ("B", "A", -3)], "S")
    except ValueError as error:
        print("error:", error)
