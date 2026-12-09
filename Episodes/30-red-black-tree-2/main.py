"""
Episode 30 — Red-Black Tree II: Delete & Fixup
درخت قرمز-سیاه (۲)

Delete = normal BST delete (a node with two children is replaced by
its in-order successor), then, if a BLACK node was removed, the path
through x is one black short ("double black"). Fix it with four cases,
where w is x's sibling:
  case 1: w is red                          -> rotate parent, makes w black
  case 2: w black, both w's children black  -> recolour w red, move up
  case 3: w black, near child red, far black -> rotate w, becomes case 4
  case 4: w black, far child red            -> rotate parent, done
Still O(log n). Insert is the same as in episode 29.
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

    # ---------- delete ----------
    def search(self, key: int) -> Node:
        node = self.root
        while node is not self.nil and node.key != key:
            node = node.left if key < node.key else node.right
        return node

    def _transplant(self, u: Node, v: Node) -> None:
        if u.parent is self.nil:
            self.root = v
        elif u is u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent  # also fine when v is the sentinel

    def _minimum(self, node: Node) -> Node:
        while node.left is not self.nil:
            node = node.left
        return node

    def delete(self, key: int) -> bool:
        z = self.search(key)
        if z is self.nil:
            return False
        y, y_color = z, z.color
        if z.left is self.nil:
            x = z.right
            self._transplant(z, z.right)
        elif z.right is self.nil:
            x = z.left
            self._transplant(z, z.left)
        else:
            y = self._minimum(z.right)  # in-order successor
            y_color = y.color
            x = y.right
            if y.parent is z:
                x.parent = y
            else:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        if y_color == BLACK:  # a black node left the tree -> fix black heights
            self._delete_fixup(x)
        return True

    def _delete_fixup(self, x: Node) -> None:
        while x is not self.root and x.color == BLACK:
            is_left = x is x.parent.left
            w = x.parent.right if is_left else x.parent.left
            near = (lambda n: n.left) if is_left else (lambda n: n.right)
            far = (lambda n: n.right) if is_left else (lambda n: n.left)
            rotate_toward_x = self._rotate_left if is_left else self._rotate_right
            rotate_away = self._rotate_right if is_left else self._rotate_left

            if w.color == RED:  # case 1
                self.log.append(f"case 1: sibling {w.key} is red, rotate parent {x.parent.key}")
                w.color = BLACK
                x.parent.color = RED
                rotate_toward_x(x.parent)
                w = x.parent.right if is_left else x.parent.left

            if near(w).color == BLACK and far(w).color == BLACK:  # case 2
                self.log.append(f"case 2: recolour sibling {w.key} red, move up")
                w.color = RED
                x = x.parent
                continue

            if far(w).color == BLACK:  # case 3
                self.log.append(f"case 3: rotate sibling {w.key}")
                near(w).color = BLACK
                w.color = RED
                rotate_away(w)
                w = x.parent.right if is_left else x.parent.left

            self.log.append(f"case 4: rotate parent {x.parent.key}")  # case 4
            w.color = x.parent.color
            x.parent.color = BLACK
            far(w).color = BLACK
            rotate_toward_x(x.parent)
            x = self.root
        x.color = BLACK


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
    for key in (28, 12, 19, 18, 7, 17, 14, 16):
        tree.insert(key)
    print("start (R = red, B = black)")
    tree.show()
    print(f"black height = {tree.black_height()}\n")

    for key in (17, 18, 19, 28):
        tree.log.clear()
        tree.delete(key)
        print(f"delete {key:>2}: {tree.log or ['no fix needed']}")
        tree.black_height()  # raises if any rule is broken

    print("\nafter deletes")
    tree.show()
    print(f"in-order: {tree.in_order()},  black height = {tree.black_height()}")

    print("\nEdge cases")
    print(f"  delete missing key 99 -> {tree.delete(99)}")
    single = RedBlackTree()
    single.insert(1)
    single.delete(1)
    print(f"  delete the only node   -> tree empty? {single.root is single.nil}")

    print("\nStress test: 2000 inserts, delete half, check rules after every delete")
    random.seed(30)
    big = RedBlackTree()
    keys = random.sample(range(100_000), 2000)
    for k in keys:
        big.insert(k)
    for k in keys[::2]:
        big.delete(k)
        big.black_height()
    print(f"  sorted? {big.in_order() == sorted(keys[1::2])},  black height = {big.black_height()}")


if __name__ == "__main__":
    main()
