# Episode 14 — Pre-order Traversal

Visit the node, then the left subtree, then the right subtree, recursively and with an explicit stack.

## Run

```bash
python main.py
```

## Ideas

- order: node → left → right
- O(n) time
- natural for copying and serializing a tree
- the iterative version pushes right before left
