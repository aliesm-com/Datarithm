# Episode 18 — Depth-First Search (DFS)

Go deep before going wide, with recursive and stack-based versions, connected components and cycle detection.

## Run

```bash
python main.py
```

## Ideas

- a `visited` set prevents infinite loops on cycles
- O(V + E) with an adjacency list
- connected components = DFS from every unvisited vertex
- gray/black colouring finds cycles in directed graphs
