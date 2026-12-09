"""
Episode 14 — Pre-order Traversal
پیمایش پیش‌ترتیب

Visit order: NODE -> left subtree -> right subtree.
The node is handled BEFORE its children, which makes pre-order the
natural way to copy or serialize a tree. Every node is visited once: O(n).

Example tree:
        1
       / \\
      2   3
     / \\   \\
    4   5   6
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Node:
    value: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None


def build_example() -> Node:
    return Node(1, Node(2, Node(4), Node(5)), Node(3, None, Node(6)))


def pre_order(node: Optional[Node], out: list[int]) -> list[int]:
    if node is None:
        return out
    out.append(node.value)       # 1. node
    pre_order(node.left, out)    # 2. left
    pre_order(node.right, out)   # 3. right
    return out


def pre_order_iterative(root: Optional[Node]) -> list[int]:
    """Same order with an explicit stack (episode 05)."""
    if root is None:
        return []
    out: list[int] = []
    stack = [root]
    while stack:
        node = stack.pop()
        out.append(node.value)
        if node.right:               # push right first so left is popped first
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out


def serialize(node: Optional[Node]) -> str:
    """Pre-order with '#' for missing children — enough to rebuild the tree."""
    if node is None:
        return "#"
    return f"{node.value} {serialize(node.left)} {serialize(node.right)}"


def main() -> None:
    root = build_example()
    print(f"recursive pre-order: {pre_order(root, [])}")
    print(f"iterative pre-order: {pre_order_iterative(root)}")
    print(f"serialized:          {serialize(root)}\n")

    print("Edge cases")
    print(f"  empty tree   -> {pre_order(None, [])}")
    print(f"  single node  -> {pre_order(Node(7), [])}")


if __name__ == "__main__":
    main()
