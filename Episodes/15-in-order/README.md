# Episode 15 — In-order Traversal

Visit the left subtree, then the node, then the right subtree. On a binary search tree this yields sorted values.

## Run

```bash
python main.py
```

## Ideas

- order: left → node → right
- on a BST, in-order output is sorted
- this gives a simple BST validity check
- iterative version: go left as far as possible, then turn right
