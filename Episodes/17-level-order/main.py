"""
Episode 17 — Level-order Traversal
پیمایش سطح‌به‌سطح

Visit the tree level by level, left to right, using a QUEUE
(episode 06): take a node from the front, add its children to the back.
Every node enters and leaves the queue once: O(n).
This is exactly BFS on a tree (episode 19).

Example tree:
        1
       / \\
      2   3
     / \\   \\
    4   5   6
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Optional


@dataclass
class Node:
    value: int
    left: Optional["Node"] = None
    right: Optional["Node"] = None


def level_order(root: Optional[Node]) -> list[int]:
    if root is None:
        return []
    out: list[int] = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        out.append(node.value)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return out


def levels(root: Optional[Node]) -> list[list[int]]:
    """Group values by level: process the queue one level at a time."""
    if root is None:
        return []
    result: list[list[int]] = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):  # exactly the nodes of this level
            node = queue.popleft()
            level.append(node.value)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result


def main() -> None:
    root = Node(1, Node(2, Node(4), Node(5)), Node(3, None, Node(6)))
    print(f"level-order:     {level_order(root)}")
    for depth, values in enumerate(levels(root)):
        print(f"  level {depth}: {values}")
    print(f"right-side view: {[level[-1] for level in levels(root)]}\n")

    print("Edge cases")
    print(f"  empty tree   -> {level_order(None)}")
    print(f"  single node  -> {levels(Node(8))}")


if __name__ == "__main__":
    main()
