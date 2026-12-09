# Episode 24 — Dijkstra's Algorithm

Single-source shortest paths with non-negative weights, using a min-heap and path reconstruction.

## Run

```bash
python main.py
```

## Ideas

- relax: dist[u] + w < dist[v]
- O((V + E) log V) with a binary heap
- skip stale heap entries
- negative weights are rejected
