"""
Episode 06 — Queue
صف

A queue is "first in, first out" (FIFO): items leave in the order
they arrived — like a line at a bakery.
Two implementations:
  * LinkedQueue  — linked list with head and tail pointers, O(1) everywhere
  * CircularQueue — fixed-size array with wrap-around indices
"""

from __future__ import annotations

from typing import Generic, Iterator, Optional, TypeVar

T = TypeVar("T")


class _Node(Generic[T]):
    def __init__(self, value: T) -> None:
        self.value = value
        self.next: Optional[_Node[T]] = None


class LinkedQueue(Generic[T]):
    def __init__(self) -> None:
        self._head: Optional[_Node[T]] = None  # front: items leave here
        self._tail: Optional[_Node[T]] = None  # back: items join here
        self._size = 0

    def enqueue(self, value: T) -> None:
        """Add to the back — O(1) thanks to the tail pointer."""
        node = _Node(value)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    def dequeue(self) -> T:
        """Remove from the front — O(1)."""
        if self._head is None:
            raise IndexError("dequeue from empty queue")
        node = self._head
        self._head = node.next
        if self._head is None:  # queue became empty
            self._tail = None
        self._size -= 1
        return node.value

    def peek(self) -> T:
        if self._head is None:
            raise IndexError("peek from empty queue")
        return self._head.value

    def is_empty(self) -> bool:
        return self._head is None

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        node = self._head
        while node is not None:
            yield node.value
            node = node.next

    def __repr__(self) -> str:
        return "front -> [" + ", ".join(map(str, self)) + "] <- back"


class CircularQueue(Generic[T]):
    """Array-backed queue: indices wrap around with modulo."""

    def __init__(self, capacity: int) -> None:
        self._data: list[Optional[T]] = [None] * capacity
        self._front = 0
        self._size = 0

    def enqueue(self, value: T) -> None:
        if self._size == len(self._data):
            raise OverflowError("queue is full")
        back = (self._front + self._size) % len(self._data)
        self._data[back] = value
        self._size += 1

    def dequeue(self) -> T:
        if self._size == 0:
            raise IndexError("dequeue from empty queue")
        value = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front + 1) % len(self._data)
        self._size -= 1
        return value  # type: ignore[return-value]

    def __repr__(self) -> str:
        return f"slots={self._data} front_index={self._front}"


def main() -> None:
    queue: LinkedQueue[str] = LinkedQueue()
    for name in ("Sara", "Reza", "Mina"):
        queue.enqueue(name)
        print(f"enqueue {name:<5} -> {queue}")
    print(f"dequeue       -> {queue.dequeue()}   now {queue}")
    print(f"peek          -> {queue.peek()}")

    print("\nCircular queue with capacity 3")
    ring: CircularQueue[int] = CircularQueue(3)
    for value in (1, 2, 3):
        ring.enqueue(value)
    print(f"  after 1,2,3        {ring}")
    print(f"  dequeue -> {ring.dequeue()}       {ring}")
    ring.enqueue(4)  # wraps around into slot 0
    print(f"  enqueue 4 (wraps)  {ring}")

    print("\nEdge case: enqueue into a full circular queue")
    try:
        ring.enqueue(5)
    except OverflowError as error:
        print(f"  OverflowError: {error}")


if __name__ == "__main__":
    main()
