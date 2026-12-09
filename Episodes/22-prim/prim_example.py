import heapq


def prim(graph, start):
    visited = {start}
    edges = [(weight, start, to) for to, weight in graph[start]]
    heapq.heapify(edges)
    mst = []
    total = 0
    while edges and len(visited) < len(graph):
        weight, frm, to = heapq.heappop(edges)
        if to in visited:
            continue
        visited.add(to)
        mst.append((frm, to, weight))
        total += weight
        for nxt, w in graph[to]:
            if nxt not in visited:
                heapq.heappush(edges, (w, to, nxt))
    return mst, total


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("A", 4), ("C", 2), ("D", 5)],
        "C": [("A", 1), ("B", 2), ("D", 8), ("E", 10)],
        "D": [("B", 5), ("C", 8), ("E", 3)],
        "E": [("C", 10), ("D", 3)],
    }
    mst, total = prim(graph, "A")
    print("MST edges:", mst)
    print("total weight:", total)

    # Edge case: a disconnected graph cannot reach every vertex
    mst, total = prim({"X": [("Y", 1)], "Y": [("X", 1)], "Z": []}, "X")
    print("disconnected ->", mst, "(Z is never reached)")
