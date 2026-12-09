"""
Episode 27 — Ford–Fulkerson (Maximum Flow)
الگوریتم فورد–فالکرسون

How much can flow from source S to sink T if each edge has a capacity?
Repeat: find an AUGMENTING PATH from S to T in the residual graph
(edges that still have spare capacity, plus "undo" edges),
push the bottleneck amount along it, update the residual graph.
Finding paths with BFS (episode 19) is the Edmonds–Karp variant: O(V · E²).
Max-flow = min-cut: the edges that are full at the end separate S from T.
"""

from __future__ import annotations

from collections import defaultdict, deque
from typing import Optional


def max_flow(capacity: dict[str, dict[str, int]], source: str, sink: str):
    residual: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for u, edges in capacity.items():
        for v, c in edges.items():
            residual[u][v] += c
            residual[v][u] += 0  # make sure the reverse edge exists

    def bfs_path() -> Optional[dict[str, str]]:
        parent = {source: source}
        queue = deque([source])
        while queue:
            u = queue.popleft()
            for v, cap in residual[u].items():
                if cap > 0 and v not in parent:
                    parent[v] = u
                    if v == sink:
                        return parent
                    queue.append(v)
        return None

    flow = 0
    while (parent := bfs_path()) is not None:
        route, v = [sink], sink
        bottleneck = float("inf")
        while v != source:  # walk back to find the smallest spare capacity
            u = parent[v]
            bottleneck = min(bottleneck, residual[u][v])
            route.append(u)
            v = u
        v = sink
        while v != source:  # push flow, open the reverse "undo" edge
            u = parent[v]
            residual[u][v] -= bottleneck
            residual[v][u] += bottleneck
            v = u
        flow += int(bottleneck)
        print(f"  augment {' -> '.join(reversed(route))}  by {int(bottleneck)}  (total {flow})")

    reachable, queue = {source}, deque([source])  # min cut: what S can still reach
    while queue:
        u = queue.popleft()
        for v, cap in residual[u].items():
            if cap > 0 and v not in reachable:
                reachable.add(v)
                queue.append(v)
    cut = [(u, v, c) for u, e in capacity.items() for v, c in e.items()
           if u in reachable and v not in reachable]
    return flow, cut


def main() -> None:
    capacity = {
        "S": {"A": 10, "B": 5},
        "A": {"B": 15, "C": 10},
        "B": {"D": 10},
        "C": {"T": 10, "D": 5},
        "D": {"T": 10},
    }
    print("Max flow S -> T")
    flow, cut = max_flow(capacity, "S", "T")
    print(f"maximum flow: {flow}")
    print(f"minimum cut edges: {cut}  (sum = {sum(c for *_, c in cut)})\n")

    print("Edge case: sink not reachable")
    flow, _ = max_flow({"S": {"A": 3}, "A": {}, "T": {}}, "S", "T")
    print(f"  maximum flow: {flow}")


if __name__ == "__main__":
    main()
