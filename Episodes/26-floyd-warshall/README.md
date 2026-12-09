# Episode 26 — Floyd–Warshall

All-pairs shortest paths with dynamic programming and a `next` table to rebuild paths.

## Run

```bash
python main.py
```

## Ideas

- dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
- O(V³) time, O(V²) memory
- negative edges are fine
- a negative value on the diagonal means a negative cycle
