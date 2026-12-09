# Episode 16 — Post-order Traversal

Visit both subtrees before the node, and use it to compute tree height and evaluate an expression tree.

## Run

```bash
python main.py
```

## Ideas

- order: left → right → node
- children are finished before their parent
- used for heights, sizes, deleting trees, evaluating expressions
- iterative version: reverse a node-right-left walk
