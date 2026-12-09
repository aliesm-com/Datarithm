"""
Episode 32 — Fibonacci Heap
هیپ فیبوناچی

A "lazy" min-heap: a list of heap-ordered trees (the root list) plus
a pointer to the minimum root. Work is postponed until extract-min.

  operation      amortized cost   how
  insert         O(1)             add a one-node tree to the root list
  meld (union)   O(1)             concatenate two root lists
  find-min       O(1)             follow the min pointer
  extract-min    O(log n)         remove min, promote its children,
                                  CONSOLIDATE trees of equal degree
  decrease-key   O(1)             cut the node to the root list;
                                  CASCADING CUT through marked parents
  delete         O(log n)         decrease-key to -inf, then extract-min

The O(1) decrease-key is what makes Dijkstra and Prim faster in theory:
O(E + V log V). The amortized costs come from a potential function:
(number of trees) + 2 · (number of marked nodes).
"""

from __future__ import annotations

import math
import random
from typing import Optional


class FibNode:
    def __init__(self, key: float, value: object = None) -> None:
        self.key = key
        self.value = value
        self.parent: Optional[FibNode] = None
        self.children: list[FibNode] = []
        self.marked = False  # lost a child since it became a child itself

    @property
    def degree(self) -> int:
        return len(self.children)


class FibonacciHeap:
    def __init__(self) -> None:
        self.roots: list[FibNode] = []
        self.min: Optional[FibNode] = None
        self.size = 0

    def insert(self, key: float, value: object = None) -> FibNode:
        node = FibNode(key, value)
        self.roots.append(node)
        if self.min is None or key < self.min.key:
            self.min = node
        self.size += 1
        return node

    def find_min(self) -> Optional[FibNode]:
        return self.min

    def meld(self, other: "FibonacciHeap") -> None:
        self.roots.extend(other.roots)
        if other.min and (self.min is None or other.min.key < self.min.key):
            self.min = other.min
        self.size += other.size
        other.roots, other.min, other.size = [], None, 0

    def extract_min(self) -> FibNode:
        z = self.min
        if z is None:
            raise IndexError("extract_min from empty heap")
        for child in z.children:  # children become roots
            child.parent = None
            child.marked = False
            self.roots.append(child)
        z.children = []
        self.roots.remove(z)
        self.size -= 1
        if self.roots:
            self._consolidate()
        else:
            self.min = None
        return z

    def _consolidate(self) -> None:
        """Link roots of equal degree until every degree is unique."""
        by_degree: dict[int, FibNode] = {}
        for node in self.roots:
            while node.degree in by_degree:
                other = by_degree.pop(node.degree)
                if other.key < node.key:
                    node, other = other, node
                other.parent = node  # the larger root becomes a child
                other.marked = False
                node.children.append(other)
            by_degree[node.degree] = node
        self.roots = list(by_degree.values())
        self.min = min(self.roots, key=lambda n: n.key)

    def decrease_key(self, node: FibNode, new_key: float) -> None:
        if new_key > node.key:
            raise ValueError("new key is greater than current key")
        node.key = new_key
        parent = node.parent
        if parent is not None and node.key < parent.key:
            self._cut(node, parent)
            self._cascading_cut(parent)
        if self.min is None or node.key < self.min.key:
            self.min = node

    def _cut(self, node: FibNode, parent: FibNode) -> None:
        parent.children.remove(node)
        node.parent = None
        node.marked = False
        self.roots.append(node)

    def _cascading_cut(self, node: FibNode) -> None:
        parent = node.parent
        if parent is None:
            return
        if not node.marked:
            node.marked = True  # first lost child: just remember it
        else:
            self._cut(node, parent)  # second lost child: cut it too
            self._cascading_cut(parent)

    def delete(self, node: FibNode) -> None:
        self.decrease_key(node, -math.inf)
        self.extract_min()

    def __len__(self) -> int:
        return self.size

    def show(self) -> None:
        def draw(node: FibNode, indent: str) -> None:
            mark = "*" if node.marked else ""
            print(f"{indent}{node.key:g}{mark}")
            for child in node.children:
                draw(child, indent + "    ")

        for root in self.roots:
            draw(root, "  ")


def main() -> None:
    heap = FibonacciHeap()
    nodes = {k: heap.insert(k) for k in (7, 18, 38, 24, 17, 23, 21, 39, 41, 52, 46, 26, 35)}
    print(f"13 inserts -> {len(heap.roots)} separate roots (lazy), min = {heap.find_min().key:g}")

    print(f"\nextract-min -> {heap.extract_min().key:g}; consolidated roots:")
    heap.show()

    print("\ndecrease-key 41 -> 2 (cut to the root list, parent 39 gets marked *)")
    heap.decrease_key(nodes[41], 2)
    heap.show()

    print("\ndecrease-key 23 -> 1 (cut, parent 21 gets marked *)")
    heap.decrease_key(nodes[23], 1)
    heap.show()

    print("\ndecrease-key 39 -> 0 (21 loses a second child -> cascading cut moves 21 too)")
    heap.decrease_key(nodes[39], 0)
    heap.show()
    print(f"min = {heap.find_min().key:g}")

    heap.delete(nodes[24])
    print(f"\ndelete 24 -> remaining keys in order: "
          f"{[heap.extract_min().key for _ in range(len(heap))]}")

    print("\nmeld two heaps")
    a, b = FibonacciHeap(), FibonacciHeap()
    for k in (5, 9):
        a.insert(k)
    for k in (3, 8):
        b.insert(k)
    a.meld(b)
    print(f"  size = {len(a)}, min = {a.find_min().key:g}")

    print("\nEdge cases")
    try:
        FibonacciHeap().extract_min()
    except IndexError as error:
        print(f"  IndexError: {error}")
    try:
        a.decrease_key(a.find_min(), 100)
    except ValueError as error:
        print(f"  ValueError: {error}")

    print("\nStress test: 3000 random operations against sorted()")
    random.seed(32)
    heap, alive = FibonacciHeap(), {}
    for i in range(3000):
        handle = heap.insert(random.randint(0, 10_000))
        alive[id(handle)] = handle
        if i % 3 == 0:
            node = random.choice(list(alive.values()))
            heap.decrease_key(node, node.key - random.randint(0, 50))
        if i % 5 == 0:
            del alive[id(heap.extract_min())]
    expected = sorted(n.key for n in alive.values())
    got = [heap.extract_min().key for _ in range(len(heap))]
    print(f"  correct order? {got == expected}  ({len(got)} keys)")


if __name__ == "__main__":
    main()
