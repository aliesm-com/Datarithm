# Episode 08 — Binary Search

Halve the search range on every step of a sorted list, with a step-by-step trace and a lower-bound variant.

## Run

```bash
python main.py
```

## Ideas

- the input must be sorted
- O(log n): one million items need about 20 steps
- `lower_bound` gives the insert position of a missing value
- edge cases: empty list, first and last element
