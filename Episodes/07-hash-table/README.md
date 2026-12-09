# Episode 07 — Hash Table

A key-value store with separate chaining for collisions and automatic resizing when the load factor gets too high.

## Run

```bash
python main.py
```

## Ideas

- hash(key) % capacity picks the bucket
- collisions share a bucket (chaining)
- load factor = items / buckets; resize keeps it low
- O(1) average for put / get / remove, O(n) worst case
