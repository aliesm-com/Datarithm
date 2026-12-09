# Episode 32 — Fibonacci Heap

A lazy heap with O(1) insert, meld and decrease-key, consolidation in extract-min, and cascading cuts.

## Run

```bash
python main.py
```

## Ideas

- insert / meld / decrease-key are O(1) amortized
- extract-min consolidates trees of equal degree: O(log n) amortized
- marked nodes trigger cascading cuts
- delete = decrease-key to -∞ + extract-min
