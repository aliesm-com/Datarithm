"""
Episode 23 — Kruskal's Algorithm
الگوریتم کراسکال

Another way to build a Minimum Spanning Tree:
sort ALL edges by weight and take each one unless it would close a cycle.
"Would it close a cycle?" = "are both ends already in the same group?",
which Union-Find (disjoint set) answers almost in O(1).
Total O(E log E), dominated by sorting.
"""

from __future__ import annotations


class UnionFind:
    def __init__(self, items: list[str]) -> None:
        self.parent = {x: x for x in items}
        self.rank = {x: 0 for x in items}

    def find(self, x: str) -> str:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, a: str, b: str) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False  # already connected
        if self.rank[ra] < self.rank[rb]:  # union by rank
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def kruskal(vertices: list[str], edges: list[tuple[str, str, int]]):
    uf = UnionFind(vertices)
    mst, total = [], 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if uf.union(u, v):
            mst.append((u, v, w))
            total += w
            print(f"  take {u}-{v} ({w})")
        else:
            print(f"  skip {u}-{v} ({w})  <- would make a cycle")
        if len(mst) == len(vertices) - 1:
            break
    return mst, total


def main() -> None:
    vertices = ["A", "B", "C", "D", "E"]
    edges = [("A", "B", 4), ("A", "C", 1), ("B", "C", 2), ("B", "D", 5),
             ("C", "D", 8), ("C", "E", 10), ("D", "E", 3)]

    print("Kruskal (same graph as the Prim episode)")
    mst, total = kruskal(vertices, edges)
    print(f"MST edges: {mst}")
    print(f"total weight: {total}\n")

    print("Edge case: disconnected graph -> a spanning forest")
    forest, weight = kruskal(["X", "Y", "Z"], [("X", "Y", 2)])
    print(f"  edges={forest}, weight={weight} (fewer than V - 1 edges)")


if __name__ == "__main__":
    main()
