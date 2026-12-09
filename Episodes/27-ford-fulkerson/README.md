# Episode 27 — Ford–Fulkerson (Maximum Flow)

Push flow along augmenting paths found with BFS (Edmonds–Karp), then read off the minimum cut.

## Run

```bash
python main.py
```

## Ideas

- residual graph with reverse "undo" edges
- bottleneck = smallest spare capacity on the path
- BFS paths give O(V · E²)
- max flow = min cut
