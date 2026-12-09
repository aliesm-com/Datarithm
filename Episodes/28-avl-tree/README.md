# Episode 28 — AVL Tree — Intro, Insert & Delete

A self-balancing binary search tree with search, insert, delete and all four rotation cases, plus a randomized stress test.

## Run

```bash
python main.py
```

## Ideas

- balance factor = height(left) - height(right), kept in [-1, 1]
- LL, RR, LR, RL rotation cases
- height stays O(log n)
- inserting sorted keys no longer makes a chain
