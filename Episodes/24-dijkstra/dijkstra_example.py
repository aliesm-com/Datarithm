import heapq


def dijkstra(graph, source):
    dist = {node: float("inf") for node in graph}
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue
        for neighbour, weight in graph[node]:
            if d + weight < dist[neighbour]:
                dist[neighbour] = d + weight
                heapq.heappush(heap, (dist[neighbour], neighbour))
    return dist


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [("E", 3)],
        "E": [],
        "F": [],
    }
    print("distances from A:", dijkstra(graph, "A"))
    # B is 3 (A -> C -> B), not 4; F is unreachable, so it stays inf
