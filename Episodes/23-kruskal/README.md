# Episode 23 — Kruskal's Algorithm

Sort all edges and add each one unless it closes a cycle, detected with Union-Find.

## Run

```bash
python main.py
```

## Ideas

- O(E log E), dominated by sorting
- Union-Find with path compression and union by rank
- same total weight as Prim on the same graph
- a disconnected graph gives a spanning forest
