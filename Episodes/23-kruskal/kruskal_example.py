def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def kruskal(vertices, edges):
    parent = {v: v for v in vertices}
    mst = []
    total = 0
    for u, v, weight in sorted(edges, key=lambda e: e[2]):
        root_u, root_v = find(parent, u), find(parent, v)
        if root_u == root_v:
            print(f"  skip {u}-{v} ({weight}): would make a cycle")
            continue
        parent[root_u] = root_v
        mst.append((u, v, weight))
        total += weight
        print(f"  take {u}-{v} ({weight})")
    return mst, total


if __name__ == "__main__":
    vertices = ["A", "B", "C", "D", "E"]
    edges = [("A", "B", 4), ("A", "C", 1), ("B", "C", 2), ("B", "D", 5),
             ("C", "D", 8), ("C", "E", 10), ("D", "E", 3)]
    mst, total = kruskal(vertices, edges)
    print("MST edges:", mst)
    print("total weight:", total)

    # Edge case: no edges at all
    print("no edges ->", kruskal(["X", "Y"], []))
