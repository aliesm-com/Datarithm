# Episode 17 — Level-order Traversal

Visit the tree level by level with a queue, and group the values by depth.

## Run

```bash
python main.py
```

## Ideas

- a queue gives the level-by-level order
- processing `len(queue)` nodes at a time separates levels
- right-side view is the last value of each level
- this is BFS on a tree
