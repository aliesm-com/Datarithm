# Episode 22 — Prim's Algorithm

Grow a minimum spanning tree from one vertex, always adding the cheapest edge to a new vertex.

## Run

```bash
python main.py
```

## Ideas

- a min-heap picks the cheapest crossing edge
- O(E log V)
- skip edges whose far end is already in the tree
- a disconnected graph has no spanning tree
