"""
Episode 20 — Heap: Intro & Operations
هیپ

A binary min-heap is a complete binary tree stored in an array where
every parent is <= its children, so the minimum is always at index 0.
For index i:  parent = (i - 1) // 2,  left = 2i + 1,  right = 2i + 2.

  push      O(log n)  add at the end, sift UP
  pop       O(log n)  move last to root, sift DOWN
  peek      O(1)
  heapify   O(n)      build from a list bottom-up

A heap is the usual way to implement a priority queue.
"""

from __future__ import annotations

from typing import Generic, Iterable, TypeVar

T = TypeVar("T")


class MinHeap(Generic[T]):
    def __init__(self, items: Iterable[T] = ()) -> None:
        self._data: list[T] = list(items)
        for i in range(len(self._data) // 2 - 1, -1, -1):  # heapify: O(n)
            self._sift_down(i)

    def push(self, value: T) -> None:
        self._data.append(value)
        self._sift_up(len(self._data) - 1)

    def pop(self) -> T:
        if not self._data:
            raise IndexError("pop from empty heap")
        root = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return root

    def peek(self) -> T:
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def __len__(self) -> int:
        return len(self._data)

    def _sift_up(self, i: int) -> None:
        while i > 0:
            parent = (i - 1) // 2
            if self._data[i] < self._data[parent]:  # type: ignore[operator]
                self._data[i], self._data[parent] = self._data[parent], self._data[i]
                i = parent
            else:
                break

    def _sift_down(self, i: int) -> None:
        n = len(self._data)
        while True:
            smallest = i
            for child in (2 * i + 1, 2 * i + 2):
                if child < n and self._data[child] < self._data[smallest]:  # type: ignore[operator]
                    smallest = child
            if smallest == i:
                return
            self._data[i], self._data[smallest] = self._data[smallest], self._data[i]
            i = smallest

    def as_array(self) -> list[T]:
        return self._data.copy()


def main() -> None:
    heap: MinHeap[int] = MinHeap()
    for value in (5, 3, 8, 1, 9, 2):
        heap.push(value)
        print(f"push {value} -> array {heap.as_array()}")

    print(f"\npeek -> {heap.peek()}")
    print("pop all:", [heap.pop() for _ in range(len(heap))])

    built = MinHeap([7, 4, 9, 1, 6, 3])
    print(f"\nheapify [7, 4, 9, 1, 6, 3] -> {built.as_array()}")

    print("\nPriority queue: (priority, task)")
    tasks: MinHeap[tuple[int, str]] = MinHeap()
    for item in ((3, "write tests"), (1, "fix prod bug"), (2, "code review")):
        tasks.push(item)
    while len(tasks):
        priority, task = tasks.pop()
        print(f"  {priority}: {task}")

    print("\nEdge case: pop from an empty heap")
    try:
        MinHeap().pop()
    except IndexError as error:
        print(f"  IndexError: {error}")


if __name__ == "__main__":
    main()
