# Episode 25 — Bellman–Ford

Single-source shortest paths that allow negative weights and detect negative cycles.

## Run

```bash
python main.py
```

## Ideas

- relax every edge V - 1 times
- O(V · E)
- stop early when a round changes nothing
- a V-th improvement means a negative cycle
