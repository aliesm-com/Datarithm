"""
Episode 29 — Red-Black Tree I: Intro & Insert
درخت قرمز-سیاه (۱)

A BST where every node is RED or BLACK and these rules hold:
  1. The root is black.
  2. Every leaf (NIL) is black.
  3. A red node has no red child.
  4. Every path from a node down to its NIL leaves has the same
     number of black nodes (its "black height").
Together they keep the height <= 2·log2(n + 1), so operations are O(log n).

Insert = normal BST insert, colour the new node RED, then fix violations:
  case 1: uncle is red             -> recolour, move up
  case 2: uncle black, "triangle"  -> rotate the parent, becomes case 3
  case 3: uncle black, "line"      -> rotate the grandparent, swap colours
"""

from __future__ import annotations

import random

RED, BLACK = "R", "B"


class Node:
    def __init__(self, key: int, color: str, nil: "Node | None" = None) -> None:
        self.key = key
        self.color = color
        self.left: Node = nil if nil else self
        self.right: Node = nil if nil else self
        self.parent: Node = nil if nil else self


class RedBlackTree:
    def __init__(self) -> None:
        self.nil = Node(0, BLACK)  # one shared black sentinel for every leaf
        self.root = self.nil
        self.log: list[str] = []

    # ---------- rotations ----------
    def _rotate_left(self, x: Node) -> None:
        y = x.right
        x.right = y.left
        if y.left is not self.nil:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is self.nil:
            self.root = y
        elif x is x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def _rotate_right(self, x: Node) -> None:
        y = x.left
        x.left = y.right
        if y.right is not self.nil:
            y.right.parent = x
        y.parent = x.parent
        if x.parent is self.nil:
            self.root = y
        elif x is x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

    # ---------- insert ----------
    def insert(self, key: int) -> None:
        z = Node(key, RED, self.nil)
        parent, node = self.nil, self.root
        while node is not self.nil:
            parent = node
            node = node.left if key < node.key else node.right
        z.parent = parent
        if parent is self.nil:
            self.root = z
        elif key < parent.key:
            parent.left = z
        else:
            parent.right = z
        self._insert_fixup(z)

    def _insert_fixup(self, z: Node) -> None:
        while z.parent.color == RED:
            grand = z.parent.parent
            parent_is_left = z.parent is grand.left
            uncle = grand.right if parent_is_left else grand.left

            if uncle.color == RED:  # case 1
                self.log.append(f"case 1 at {z.key}: recolour")
                z.parent.color = uncle.color = BLACK
                grand.color = RED
                z = grand
                continue

            inner = z is (z.parent.right if parent_is_left else z.parent.left)
            if inner:  # case 2: triangle -> line
                self.log.append(f"case 2 at {z.key}: rotate parent {z.parent.key}")
                z = z.parent
                if parent_is_left:
                    self._rotate_left(z)
                else:
                    self._rotate_right(z)

            self.log.append(f"case 3 at {z.key}: rotate grandparent {grand.key}")
            z.parent.color = BLACK  # case 3
            grand.color = RED
            if parent_is_left:
                self._rotate_right(grand)
            else:
                self._rotate_left(grand)
        self.root.color = BLACK

    # ---------- helpers ----------
    def in_order(self) -> list[int]:
        out: list[int] = []

        def walk(n: Node) -> None:
            if n is not self.nil:
                walk(n.left)
                out.append(n.key)
                walk(n.right)

        walk(self.root)
        return out

    def black_height(self) -> int:
        """Check all four rules; return the black height or raise."""
        if self.root.color != BLACK:
            raise AssertionError("rule 1: root must be black")

        def check(n: Node) -> int:
            if n is self.nil:
                return 1
            if n.color == RED and (n.left.color == RED or n.right.color == RED):
                raise AssertionError(f"rule 3: red node {n.key} has a red child")
            left, right = check(n.left), check(n.right)
            if left != right:
                raise AssertionError(f"rule 4: black heights differ under {n.key}")
            return left + (1 if n.color == BLACK else 0)

        return check(self.root)

    def show(self) -> None:
        def draw(n: Node, prefix: str, is_left: bool) -> None:
            if n is self.nil:
                return
            draw(n.right, prefix + ("│   " if is_left else "    "), False)
            print(prefix + ("└── " if is_left else "┌── ") + f"{n.key}{n.color}")
            draw(n.left, prefix + ("    " if is_left else "│   "), True)

        draw(self.root, "", True)


def main() -> None:
    tree = RedBlackTree()
    for key in (10, 5, 7, 20, 30, 25, 28):
        tree.log.clear()
        tree.insert(key)
        print(f"insert {key:>2}: {tree.log or ['no fix needed']}")

    print("\n(R = red, B = black)")
    tree.show()
    print(f"\nin-order: {tree.in_order()}")
    print(f"rules hold, black height = {tree.black_height()}")

    print("\nStress test: 1000 random inserts")
    random.seed(29)
    big = RedBlackTree()
    keys = random.sample(range(100_000), 1000)
    for k in keys:
        big.insert(k)
    print(f"  sorted? {big.in_order() == sorted(keys)},  black height = {big.black_height()}")


if __name__ == "__main__":
    main()
