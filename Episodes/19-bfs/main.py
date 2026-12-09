"""
Episode 19 — Breadth-First Search (BFS)
جست‌وجوی سطح‌اول

Explore the graph in "rings": first all neighbours of the start,
then their neighbours, and so on — using a QUEUE (episode 06).
Because of that order, BFS finds the shortest path in an
UNWEIGHTED graph (fewest edges). Runs in O(V + E).
"""

from __future__ import annotations

from collections import deque
from typing import Optional

Graph = dict[str, list[str]]


def bfs(graph: Graph, start: str) -> tuple[list[str], dict[str, int]]:
    """Return visit order and distance (in edges) from start."""
    distance = {start: 0}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in distance:  # mark when enqueued, not when popped
                distance[neighbour] = distance[node] + 1
                queue.append(neighbour)
    return order, distance


def shortest_path(graph: Graph, start: str, goal: str) -> Optional[list[str]]:
    parent: dict[str, Optional[str]] = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node == goal:
            path = []
            current: Optional[str] = node
            while current is not None:
                path.append(current)
                current = parent[current]
            return path[::-1]
        for neighbour in graph[node]:
            if neighbour not in parent:
                parent[neighbour] = node
                queue.append(neighbour)
    return None  # goal not reachable


def main() -> None:
    #   A --- B --- D        G --- H
    #   |     |
    #   C --- E --- F
    graph: Graph = {
        "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "E"],
        "D": ["B"], "E": ["B", "C", "F"], "F": ["E"],
        "G": ["H"], "H": ["G"],
    }
    order, distance = bfs(graph, "A")
    print(f"BFS order from A: {order}")
    print(f"distances:        {distance}\n")

    print(f"shortest path A -> F: {shortest_path(graph, 'A', 'F')}")
    print(f"shortest path D -> C: {shortest_path(graph, 'D', 'C')}\n")

    print("Edge cases")
    print(f"  start == goal    -> {shortest_path(graph, 'A', 'A')}")
    print(f"  unreachable A->G -> {shortest_path(graph, 'A', 'G')}")


if __name__ == "__main__":
    main()
