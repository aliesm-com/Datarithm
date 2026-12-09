from collections import deque


def bfs(capacity, source, sink, parent):
    visited = {source}
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in capacity[u]:
            if v not in visited and capacity[u][v] > 0:
                visited.add(v)
                parent[v] = u
                if v == sink:
                    return True
                queue.append(v)
    return False


def max_flow(capacity, source, sink):
    # residual graph: add reverse edges with capacity 0
    for u in list(capacity):
        for v in list(capacity[u]):
            capacity.setdefault(v, {}).setdefault(u, 0)
    flow = 0
    parent = {}
    while bfs(capacity, source, sink, parent):
        bottleneck = float("inf")
        v = sink
        while v != source:
            bottleneck = min(bottleneck, capacity[parent[v]][v])
            v = parent[v]
        v = sink
        while v != source:
            capacity[parent[v]][v] -= bottleneck
            capacity[v][parent[v]] += bottleneck
            v = parent[v]
        flow += bottleneck
        print("  push", bottleneck, "| total", flow)
    return flow


if __name__ == "__main__":
    capacity = {
        "S": {"A": 10, "B": 5},
        "A": {"B": 15, "C": 10},
        "B": {"D": 10},
        "C": {"T": 10, "D": 5},
        "D": {"T": 10},
        "T": {},
    }
    print("max flow:", max_flow(capacity, "S", "T"))

    # Edge case: sink not reachable
    print("unreachable sink ->", max_flow({"S": {"A": 3}, "A": {}, "T": {}}, "S", "T"))
