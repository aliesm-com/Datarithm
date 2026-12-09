# Episode 06 — Queue

A first-in, first-out structure, built twice: as a linked list with head and tail pointers, and as a fixed-size circular array.

## Run

```bash
python main.py
```

## Ideas

- FIFO: enqueue at the back, dequeue at the front
- the tail pointer makes enqueue O(1)
- a circular buffer wraps indices with modulo
- queues power level-order traversal and BFS (episodes 17, 19)
