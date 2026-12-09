"""
Episode 22 — Prim's Algorithm
الگوریتم پریم

Minimum Spanning Tree (MST): connect all vertices with the smallest
total edge weight and no cycles.
Prim grows ONE tree from a start vertex: at every step it adds the
cheapest edge that connects the tree to a new vertex.
A min-heap (episode 20) picks that edge: O(E log V).
Python's `heapq` is the same binary heap, so we use it here.
"""

from __future__ import annotations

import heapq

Graph = dict[str, list[tuple[str, int]]]  # vertex -> [(neighbour, weight)]


def add_edge(graph: Graph, u: str, v: str, w: int) -> None:
    graph.setdefault(u, []).append((v, w))
    graph.setdefault(v, []).append((u, w))


def prim(graph: Graph, start: str) -> tuple[list[tuple[str, str, int]], int]:
    in_tree = {start}
    edges = [(w, start, v) for v, w in graph[start]]
    heapq.heapify(edges)
    mst: list[tuple[str, str, int]] = []
    total = 0

    while edges and len(in_tree) < len(graph):
        w, u, v = heapq.heappop(edges)
        if v in in_tree:
            continue  # this edge would create a cycle
        in_tree.add(v)
        mst.append((u, v, w))
        total += w
        print(f"  add {u}-{v} (weight {w})   tree = {sorted(in_tree)}")
        for nxt, nw in graph[v]:
            if nxt not in in_tree:
                heapq.heappush(edges, (nw, v, nxt))

    if len(in_tree) < len(graph):
        raise ValueError("graph is not connected — no spanning tree exists")
    return mst, total


def main() -> None:
    graph: Graph = {}
    for u, v, w in [("A", "B", 4), ("A", "C", 1), ("B", "C", 2),
                    ("B", "D", 5), ("C", "D", 8), ("C", "E", 10), ("D", "E", 3)]:
        add_edge(graph, u, v, w)

    print("Prim from A")
    mst, total = prim(graph, "A")
    print(f"MST edges: {mst}")
    print(f"total weight: {total}\n")

    print("Edge case: disconnected graph")
    broken: Graph = {}
    add_edge(broken, "X", "Y", 1)
    broken["Z"] = []
    try:
        prim(broken, "X")
    except ValueError as error:
        print(f"  ValueError: {error}")


if __name__ == "__main__":
    main()
