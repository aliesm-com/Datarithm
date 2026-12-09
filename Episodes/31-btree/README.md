# Episode 31 — B-Tree — Intro, Search, Insert & Delete

A B-tree of minimum degree t with proactive splitting on insert and borrowing or merging on delete.

## Run

```bash
python main.py
```

## Ideas

- non-root nodes hold t - 1 to 2t - 1 keys
- all leaves are at the same depth
- insert splits full nodes on the way down
- delete: leaf, predecessor/successor, merge, borrow
