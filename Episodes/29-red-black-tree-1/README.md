# Episode 29 — Red-Black Tree I — Intro & Insert

The red-black rules, left and right rotations, and insert with the three fix-up cases.

## Run

```bash
python main.py
```

## Ideas

- four rules keep height <= 2·log2(n + 1)
- a shared black NIL sentinel for every leaf
- insert fix-up: recolour, triangle, line
- a checker verifies every rule
