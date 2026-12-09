"""
Episode 16 — Post-order Traversal
پیمایش پس‌ترتیب

Visit order: left subtree -> right subtree -> NODE.
Children are finished BEFORE their parent, so post-order is the right
choice when a node needs its children's results first: tree height,
folder sizes, deleting a tree, evaluating an expression. O(n).

Example tree:
        1
       / \\
      2   3
     / \\   \\
    4   5   6
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Union


@dataclass
class Node:
    value: Union[int, str]
    left: Optional["Node"] = None
    right: Optional["Node"] = None


def post_order(node: Optional[Node], out: list) -> list:
    if node is None:
        return out
    post_order(node.left, out)   # 1. left
    post_order(node.right, out)  # 2. right
    out.append(node.value)       # 3. node
    return out


def post_order_iterative(root: Optional[Node]) -> list:
    """Two stacks: produce node-right-left, then reverse it."""
    if root is None:
        return []
    stack, out = [root], []
    while stack:
        node = stack.pop()
        out.append(node.value)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return out[::-1]


def height(node: Optional[Node]) -> int:
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))  # children first


def evaluate(node: Node) -> float:
    """Expression tree: leaves are numbers, inner nodes are operators."""
    if node.left is None and node.right is None:
        return float(node.value)
    a, b = evaluate(node.left), evaluate(node.right)  # type: ignore[arg-type]
    return {"+": a + b, "-": a - b, "*": a * b, "/": a / b}[str(node.value)]


def main() -> None:
    root = Node(1, Node(2, Node(4), Node(5)), Node(3, None, Node(6)))
    print(f"recursive post-order: {post_order(root, [])}")
    print(f"iterative post-order: {post_order_iterative(root)}")
    print(f"tree height:          {height(root)}\n")

    # (3 + 2) * (8 - 4)
    expr = Node("*", Node("+", Node(3), Node(2)), Node("-", Node(8), Node(4)))
    print(f"expression in post-order: {' '.join(map(str, post_order(expr, [])))}")
    print(f"value of (3 + 2) * (8 - 4) = {evaluate(expr):g}\n")

    print("Edge cases")
    print(f"  empty tree   -> {post_order(None, [])}, height={height(None)}")
    print(f"  single node  -> {post_order_iterative(Node(7))}")


if __name__ == "__main__":
    main()
