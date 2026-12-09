"""
Episode 15 — In-order Traversal
پیمایش میان‌ترتیب

Visit order: left subtree -> NODE -> right subtree.
On a binary search tree (left < node < right) in-order visits the
values in sorted order. Every node is visited once: O(n).

Example BST:
          8
        /   \\
       3     10
      / \\      \\
     1   6      14
        / \\
       4   7
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Node:
    value: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None


def bst_insert(root: Optional[Node], value: int) -> Node:
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = bst_insert(root.left, value)
    else:
        root.right = bst_insert(root.right, value)
    return root


def in_order(node: Optional[Node], out: list[int]) -> list[int]:
    if node is None:
        return out
    in_order(node.left, out)     # 1. left
    out.append(node.value)       # 2. node
    in_order(node.right, out)    # 3. right
    return out


def in_order_iterative(root: Optional[Node]) -> list[int]:
    """Walk left as far as possible, visit, then turn right."""
    out: list[int] = []
    stack: list[Node] = []
    node = root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.value)
        node = node.right
    return out


def is_bst(root: Optional[Node]) -> bool:
    values = in_order(root, [])
    return all(a < b for a, b in zip(values, values[1:]))


def main() -> None:
    root: Optional[Node] = None
    for value in (8, 3, 10, 1, 6, 14, 4, 7):
        root = bst_insert(root, value)

    print("inserted:            [8, 3, 10, 1, 6, 14, 4, 7]")
    print(f"recursive in-order:  {in_order(root, [])}")
    print(f"iterative in-order:  {in_order_iterative(root)}")
    print(f"is a valid BST?      {is_bst(root)}\n")

    broken = Node(5, Node(2), Node(4))  # 4 is on the right of 5 -> invalid
    print(f"broken tree in-order {in_order(broken, [])} -> is_bst={is_bst(broken)}\n")

    print("Edge cases")
    print(f"  empty tree   -> {in_order(None, [])}")
    print(f"  single node  -> {in_order_iterative(Node(9))}")


if __name__ == "__main__":
    main()
