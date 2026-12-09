"""
Episode 24 — Dijkstra's Algorithm
الگوریتم دایکسترا

Shortest paths from one source in a graph with NON-NEGATIVE weights.
Always settle the unvisited vertex with the smallest known distance
(a min-heap picks it), then try to RELAX its outgoing edges:
    if dist[u] + w < dist[v]: dist[v] = dist[u] + w
With a binary heap: O((V + E) log V).
Negative weights break it — that is what Bellman–Ford (episode 25) is for.
"""

from __future__ import annotations

import heapq
import math
from typing import Optional

Graph = dict[str, list[tuple[str, int]]]


def dijkstra(graph: Graph, source: str) -> tuple[dict[str, float], dict[str, Optional[str]]]:
    dist: dict[str, float] = {v: math.inf for v in graph}
    prev: dict[str, Optional[str]] = {v: None for v in graph}
    dist[source] = 0
    heap = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # stale heap entry
        for v, w in graph[u]:
            if w < 0:
                raise ValueError("Dijkstra needs non-negative weights")
            if d + w < dist[v]:
                dist[v] = d + w
                prev[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, prev


def path_to(prev: dict[str, Optional[str]], target: str) -> list[str]:
    path = []
    node: Optional[str] = target
    while node is not None:
        path.append(node)
        node = prev[node]
    return path[::-1]


def main() -> None:
    graph: Graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [("E", 3)],
        "E": [],
        "F": [],  # unreachable
    }
    dist, prev = dijkstra(graph, "A")
    print("Shortest distances from A")
    for v in graph:
        if math.isinf(dist[v]):
            print(f"  {v}: unreachable")
        else:
            print(f"  {v}: {dist[v]:<3} path {' -> '.join(path_to(prev, v))}")

    print("\nNote: A->B directly costs 4, but A->C->B costs 3, so Dijkstra picks C first.")

    print("\nEdge case: negative edge")
    try:
        dijkstra({"A": [("B", -2)], "B": []}, "A")
    except ValueError as error:
        print(f"  ValueError: {error}")


if __name__ == "__main__":
    main()
