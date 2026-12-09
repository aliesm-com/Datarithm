# Episode 13 — Quick Sort

Partition around a pivot and sort both sides recursively, with a comparison of fixed and random pivots on sorted input.

## Run

```bash
python main.py
```

## Ideas

- Lomuto partition with the last element as pivot
- O(n log n) on average
- O(n²) when the pivot is always an extreme value
- a random pivot avoids the bad case in practice
