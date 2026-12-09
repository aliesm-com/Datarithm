"""
Episode 28 — AVL Tree: Intro, Insert & Delete
درخت AVL

A binary search tree that keeps itself balanced: for every node,
the heights of the left and right subtrees differ by at most 1.
After an insert or delete, walk back up and fix any node whose
balance factor became ±2 with one of four rotation cases:
  LL -> right rotation      RR -> left rotation
  LR -> left, then right     RL -> right, then left
Height stays O(log n), so search, insert and delete are O(log n).
"""

from __future__ import annotations

import random
from typing import Optional


class Node:
    def __init__(self, key: int) -> None:
        self.key = key
        self.left: Optional[Node] = None
        self.right: Optional[Node] = None
        self.height = 1


def height(node: Optional[Node]) -> int:
    return node.height if node else 0


def update(node: Node) -> None:
    node.height = 1 + max(height(node.left), height(node.right))


def balance(node: Optional[Node]) -> int:
    return height(node.left) - height(node.right) if node else 0


def rotate_right(y: Node) -> Node:
    x = y.left
    assert x is not None
    y.left = x.right
    x.right = y
    update(y)
    update(x)
    return x


def rotate_left(x: Node) -> Node:
    y = x.right
    assert y is not None
    x.right = y.left
    y.left = x
    update(x)
    update(y)
    return y


def rebalance(node: Node, log: list[str]) -> Node:
    update(node)
    b = balance(node)
    if b > 1:
        if balance(node.left) < 0:
            log.append(f"LR at {node.key}")
            node.left = rotate_left(node.left)  # type: ignore[arg-type]
        else:
            log.append(f"LL at {node.key}")
        return rotate_right(node)
    if b < -1:
        if balance(node.right) > 0:
            log.append(f"RL at {node.key}")
            node.right = rotate_right(node.right)  # type: ignore[arg-type]
        else:
            log.append(f"RR at {node.key}")
        return rotate_left(node)
    return node


def insert(node: Optional[Node], key: int, log: list[str]) -> Node:
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key, log)
    elif key > node.key:
        node.right = insert(node.right, key, log)
    else:
        return node  # no duplicates
    return rebalance(node, log)


def delete(node: Optional[Node], key: int, log: list[str]) -> Optional[Node]:
    if node is None:
        return None
    if key < node.key:
        node.left = delete(node.left, key, log)
    elif key > node.key:
        node.right = delete(node.right, key, log)
    else:
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left
        successor = node.right  # smallest key in the right subtree
        while successor.left:
            successor = successor.left
        node.key = successor.key
        node.right = delete(node.right, successor.key, log)
    return rebalance(node, log)


def search(node: Optional[Node], key: int) -> bool:
    while node:
        if key == node.key:
            return True
        node = node.left if key < node.key else node.right
    return False


def in_order(node: Optional[Node]) -> list[int]:
    return in_order(node.left) + [node.key] + in_order(node.right) if node else []


def show(node: Optional[Node], prefix: str = "", is_left: bool = True) -> None:
    if node is None:
        return
    show(node.right, prefix + ("│   " if is_left else "    "), False)
    print(prefix + ("└── " if is_left else "┌── ") + f"{node.key} (h={node.height})")
    show(node.left, prefix + ("    " if is_left else "│   "), True)


def is_avl(node: Optional[Node]) -> bool:
    if node is None:
        return True
    return (abs(balance(node)) <= 1 and node.height == 1 + max(height(node.left), height(node.right))
            and is_avl(node.left) and is_avl(node.right))


def main() -> None:
    root: Optional[Node] = None
    for key in (10, 20, 30, 40, 50, 25):
        log: list[str] = []
        root = insert(root, key, log)
        print(f"insert {key:>2}  rotations: {log or '-'}")
    print()
    show(root)

    print(f"\nsearch 25 -> {search(root, 25)},  search 99 -> {search(root, 99)}")

    for key in (40, 50):
        log = []
        root = delete(root, key, log)
        print(f"delete {key}  rotations: {log or '-'}")
    print()
    show(root)
    print(f"\nin-order: {in_order(root)}")

    print("\nStress test: 1000 random inserts and deletes")
    random.seed(28)
    keys = random.sample(range(10_000), 1000)
    big: Optional[Node] = None
    for k in keys:
        big = insert(big, k, [])
    for k in keys[::2]:
        big = delete(big, k, [])
    print(f"  still AVL? {is_avl(big)},  sorted? {in_order(big) == sorted(keys[1::2])},"
          f"  height={height(big)} for {len(keys) // 2} keys")

    print("\nEdge case: inserting 1..7 in order (worst case for a plain BST)")
    chain: Optional[Node] = None
    for k in range(1, 8):
        chain = insert(chain, k, [])
    print(f"  height = {height(chain)} instead of 7")


if __name__ == "__main__":
    main()
