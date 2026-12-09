# Episode 30 — Red-Black Tree II — Delete & Fixup

Red-black delete with transplant and the four delete fix-up cases; the example triggers all of them.

## Run

```bash
python main.py
```

## Ideas

- removing a black node leaves a "double black"
- cases: red sibling, black sibling with black children, near red child, far red child
- rules are re-checked after every delete in the stress test
- insert is the same as episode 29
