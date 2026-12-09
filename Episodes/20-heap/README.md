# Episode 20 — Heap: Intro & Operations

A binary min-heap stored in an array, built from scratch, and used as a priority queue.

## Run

```bash
python main.py
```

## Ideas

- parent = (i - 1) // 2, children = 2i + 1 and 2i + 2
- push and pop are O(log n), peek is O(1)
- bottom-up heapify is O(n)
- a heap is the usual priority queue
