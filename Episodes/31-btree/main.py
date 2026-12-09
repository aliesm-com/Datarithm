"""
Episode 31 — B-Tree: Intro, Search, Insert & Delete
بی‌تری

A B-tree of minimum degree t stores many sorted keys per node:
  * every node except the root has between t - 1 and 2t - 1 keys
  * a node with k keys has k + 1 children (unless it is a leaf)
  * all leaves are at the same depth
Wide, shallow nodes mean few disk reads, which is why databases and
file systems use B-trees. Height is O(log_t n); search, insert and
delete are O(t · log_t n).

Insert splits full nodes on the way DOWN, so there is always room.
Delete makes sure every node we step into has at least t keys
(borrowing from a sibling or merging), so removing a key never underflows.
"""

from __future__ import annotations

import random
from typing import Optional


class BTreeNode:
    def __init__(self, leaf: bool) -> None:
        self.keys: list[int] = []
        self.children: list[BTreeNode] = []
        self.leaf = leaf


class BTree:
    def __init__(self, t: int) -> None:
        if t < 2:
            raise ValueError("minimum degree t must be at least 2")
        self.t = t
        self.root = BTreeNode(leaf=True)

    # ---------- search ----------
    def search(self, key: int, node: Optional[BTreeNode] = None) -> bool:
        node = node or self.root
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        if i < len(node.keys) and node.keys[i] == key:
            return True
        return False if node.leaf else self.search(key, node.children[i])

    # ---------- insert ----------
    def insert(self, key: int) -> None:
        root = self.root
        if len(root.keys) == 2 * self.t - 1:  # full root: the tree grows in height
            new_root = BTreeNode(leaf=False)
            new_root.children.append(root)
            self._split_child(new_root, 0)
            self.root = new_root
        self._insert_non_full(self.root, key)

    def _split_child(self, parent: BTreeNode, i: int) -> None:
        t = self.t
        full = parent.children[i]
        right = BTreeNode(leaf=full.leaf)
        middle = full.keys[t - 1]
        right.keys = full.keys[t:]
        full.keys = full.keys[: t - 1]
        if not full.leaf:
            right.children = full.children[t:]
            full.children = full.children[:t]
        parent.keys.insert(i, middle)  # middle key moves up
        parent.children.insert(i + 1, right)

    def _insert_non_full(self, node: BTreeNode, key: int) -> None:
        i = len(node.keys) - 1
        if node.leaf:
            while i >= 0 and key < node.keys[i]:
                i -= 1
            node.keys.insert(i + 1, key)
            return
        while i >= 0 and key < node.keys[i]:
            i -= 1
        i += 1
        if len(node.children[i].keys) == 2 * self.t - 1:
            self._split_child(node, i)
            if key > node.keys[i]:
                i += 1
        self._insert_non_full(node.children[i], key)

    # ---------- delete ----------
    def delete(self, key: int) -> bool:
        if not self.search(key):
            return False
        self._delete(self.root, key)
        if not self.root.keys and not self.root.leaf:  # root emptied: shrink height
            self.root = self.root.children[0]
        return True

    def _delete(self, node: BTreeNode, key: int) -> None:
        t = self.t
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1

        if i < len(node.keys) and node.keys[i] == key:
            if node.leaf:  # case 1: key in a leaf
                node.keys.pop(i)
                return
            left, right = node.children[i], node.children[i + 1]
            if len(left.keys) >= t:  # case 2a: replace with predecessor
                pred = self._max_key(left)
                node.keys[i] = pred
                self._delete(left, pred)
            elif len(right.keys) >= t:  # case 2b: replace with successor
                succ = self._min_key(right)
                node.keys[i] = succ
                self._delete(right, succ)
            else:  # case 2c: merge both children around the key
                self._merge(node, i)
                self._delete(left, key)
            return

        # case 3: key is in the subtree children[i]; make sure it has >= t keys
        child = node.children[i]
        if len(child.keys) == t - 1:
            if i > 0 and len(node.children[i - 1].keys) >= t:
                self._borrow_from_left(node, i)
            elif i < len(node.children) - 1 and len(node.children[i + 1].keys) >= t:
                self._borrow_from_right(node, i)
            else:
                if i == len(node.children) - 1:
                    i -= 1
                self._merge(node, i)
                child = node.children[i]
        self._delete(child, key)

    def _borrow_from_left(self, node: BTreeNode, i: int) -> None:
        child, sibling = node.children[i], node.children[i - 1]
        child.keys.insert(0, node.keys[i - 1])
        node.keys[i - 1] = sibling.keys.pop()
        if not sibling.leaf:
            child.children.insert(0, sibling.children.pop())

    def _borrow_from_right(self, node: BTreeNode, i: int) -> None:
        child, sibling = node.children[i], node.children[i + 1]
        child.keys.append(node.keys[i])
        node.keys[i] = sibling.keys.pop(0)
        if not sibling.leaf:
            child.children.append(sibling.children.pop(0))

    def _merge(self, node: BTreeNode, i: int) -> None:
        left, right = node.children[i], node.children[i + 1]
        left.keys.append(node.keys.pop(i))
        left.keys.extend(right.keys)
        left.children.extend(right.children)
        node.children.pop(i + 1)

    @staticmethod
    def _max_key(node: BTreeNode) -> int:
        while not node.leaf:
            node = node.children[-1]
        return node.keys[-1]

    @staticmethod
    def _min_key(node: BTreeNode) -> int:
        while not node.leaf:
            node = node.children[0]
        return node.keys[0]

    # ---------- helpers ----------
    def show(self) -> None:
        level = [self.root]
        depth = 0
        while level:
            print(f"  level {depth}: " + "  ".join(str(n.keys) for n in level))
            level = [c for n in level for c in n.children]
            depth += 1

    def keys_in_order(self, node: Optional[BTreeNode] = None) -> list[int]:
        node = node or self.root
        if node.leaf:
            return list(node.keys)
        out: list[int] = []
        for i, key in enumerate(node.keys):
            out += self.keys_in_order(node.children[i]) + [key]
        return out + self.keys_in_order(node.children[-1])

    def is_valid(self) -> bool:
        leaf_depths: set[int] = set()

        def check(node: BTreeNode, depth: int, is_root: bool) -> bool:
            if not is_root and not (self.t - 1 <= len(node.keys) <= 2 * self.t - 1):
                return False
            if node.leaf:
                leaf_depths.add(depth)
                return True
            if len(node.children) != len(node.keys) + 1:
                return False
            return all(check(c, depth + 1, False) for c in node.children)

        keys = self.keys_in_order()
        return check(self.root, 0, True) and len(leaf_depths) <= 1 and keys == sorted(keys)


def main() -> None:
    tree = BTree(t=2)  # 1..3 keys per node (a 2-3-4 tree)
    for key in (10, 20, 5, 6, 12, 30, 7, 17):
        tree.insert(key)
    print("after inserting 10, 20, 5, 6, 12, 30, 7, 17  (t = 2)")
    tree.show()

    print(f"\nsearch 12 -> {tree.search(12)},  search 13 -> {tree.search(13)}")

    for key in (6, 10, 20):
        tree.delete(key)
        print(f"\ndelete {key}")
        tree.show()

    print(f"\nkeys in order: {tree.keys_in_order()},  valid? {tree.is_valid()}")
    print(f"delete missing key 99 -> {tree.delete(99)}")

    print("\nStress test: t = 3, 2000 inserts, delete half")
    random.seed(31)
    big = BTree(t=3)
    keys = random.sample(range(100_000), 2000)
    for k in keys:
        big.insert(k)
    for k in keys[::2]:
        big.delete(k)
    height, node = 0, big.root
    while not node.leaf:
        node, height = node.children[0], height + 1
    print(f"  valid? {big.is_valid()},  keys correct? {big.keys_in_order() == sorted(keys[1::2])},"
          f"  height = {height}")


if __name__ == "__main__":
    main()
