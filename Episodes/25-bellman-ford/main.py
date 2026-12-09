"""
Episode 25 — Bellman–Ford
الگوریتم بلمن–فورد

Shortest paths from one source, and negative weights are allowed.
Idea: a shortest path uses at most V - 1 edges, so relaxing EVERY edge
V - 1 times is enough. If a V-th round still improves something,
the graph has a negative cycle reachable from the source.
Time O(V · E) — slower than Dijkstra, but more general.
"""

from __future__ import annotations

import math

Edge = tuple[str, str, int]


def bellman_ford(vertices: list[str], edges: list[Edge], source: str, trace: bool = False):
    dist: dict[str, float] = {v: math.inf for v in vertices}
    dist[source] = 0

    for round_no in range(1, len(vertices)):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if trace:
            shown = {k: ("∞" if math.isinf(d) else int(d)) for k, d in dist.items()}
            print(f"  round {round_no}: {shown}")
        if not changed:  # nothing improved -> already final
            break

    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            raise ValueError(f"negative cycle detected (edge {u}->{v} still relaxes)")
    return dist


def main() -> None:
    vertices = ["S", "A", "B", "C", "D"]
    edges: list[Edge] = [
        ("S", "A", 6), ("S", "B", 7), ("A", "C", 5), ("A", "D", -4),
        ("B", "C", -3), ("B", "D", 9), ("C", "A", -2), ("D", "C", 7),
    ]
    print("Graph with negative edges (no negative cycle)")
    dist = bellman_ford(vertices, edges, "S", trace=True)
    print(f"final distances from S: { {k: int(d) for k, d in dist.items()} }\n")

    print("Graph with a negative cycle A -> B -> A (total -1)")
    try:
        bellman_ford(["S", "A", "B"], [("S", "A", 1), ("A", "B", 2), ("B", "A", -3)], "S")
    except ValueError as error:
        print(f"  ValueError: {error}")


if __name__ == "__main__":
    main()
