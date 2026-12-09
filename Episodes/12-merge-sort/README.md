# Episode 12 — Merge Sort

Divide and conquer: split in half, sort each half recursively, merge the sorted halves. The trace prints every split and merge.

## Run

```bash
python main.py
```

## Ideas

- O(n log n) in every case
- log n levels × O(n) merge work per level
- stable (`<=` in merge)
- needs O(n) extra memory
