"""
Episode 26 — Floyd–Warshall
الگوریتم فلوید–وارشال

Shortest paths between ALL pairs of vertices, negative edges allowed.
Dynamic programming: for each vertex k, ask every pair (i, j)
"is going through k shorter?"
    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
Three nested loops: O(V³) time, O(V²) memory.
A negative number on the diagonal means a negative cycle.
"""

from __future__ import annotations

import math
from typing import Optional

INF = math.inf


def floyd_warshall(weights: list[list[float]]):
    n = len(weights)
    dist = [row.copy() for row in weights]
    nxt: list[list[Optional[int]]] = [
        [j if weights[i][j] != INF and i != j else None for j in range(n)] for i in range(n)
    ]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    nxt[i][j] = nxt[i][k]
    has_negative_cycle = any(dist[i][i] < 0 for i in range(n))
    return dist, nxt, has_negative_cycle


def path(nxt: list[list[Optional[int]]], i: int, j: int) -> list[int]:
    if i == j:
        return [i]
    if nxt[i][j] is None:
        return []
    route = [i]
    while i != j:
        i = nxt[i][j]  # type: ignore[assignment]
        route.append(i)
    return route


def show(matrix: list[list[float]], names: str) -> None:
    print("      " + "  ".join(f"{c:>4}" for c in names))
    for name, row in zip(names, matrix):
        cells = "  ".join(f"{'∞' if v == INF else int(v):>4}" for v in row)
        print(f"  {name}   {cells}")


def main() -> None:
    names = "ABCD"
    weights = [
        [0,   3,   INF, 7],
        [8,   0,   2,   INF],
        [5,   INF, 0,   1],
        [2,   INF, INF, 0],
    ]
    print("Input weights")
    show(weights, names)

    dist, nxt, negative = floyd_warshall(weights)
    print("\nAll-pairs shortest distances")
    show(dist, names)
    route = path(nxt, 0, 3)
    print(f"\npath A -> D: {' -> '.join(names[v] for v in route)} (cost {int(dist[0][3])})")
    print(f"negative cycle? {negative}\n")

    print("Edge case: negative cycle")
    _, _, negative = floyd_warshall([[0, 1], [-2, 0]])
    print(f"  A->B = 1, B->A = -2 -> negative cycle? {negative}")


if __name__ == "__main__":
    main()
