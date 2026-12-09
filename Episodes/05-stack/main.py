"""
Episode 05 — Stack
پشته

A stack is "last in, first out" (LIFO): the last item pushed
is the first one popped — like a pile of plates.
Here it is built on a singly linked list, so push and pop are O(1).
"""

from __future__ import annotations

from typing import Generic, Iterator, Optional, TypeVar

T = TypeVar("T")


class _Node(Generic[T]):
    def __init__(self, value: T, below: Optional["_Node[T]"] = None) -> None:
        self.value = value
        self.below = below


class Stack(Generic[T]):
    def __init__(self) -> None:
        self._top: Optional[_Node[T]] = None
        self._size = 0

    def push(self, value: T) -> None:
        """Put a value on top — O(1)."""
        self._top = _Node(value, self._top)
        self._size += 1

    def pop(self) -> T:
        """Remove and return the top value — O(1)."""
        if self._top is None:
            raise IndexError("pop from empty stack")
        node = self._top
        self._top = node.below
        self._size -= 1
        return node.value

    def peek(self) -> T:
        """Look at the top value without removing it — O(1)."""
        if self._top is None:
            raise IndexError("peek from empty stack")
        return self._top.value

    def is_empty(self) -> bool:
        return self._top is None

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        node = self._top
        while node is not None:
            yield node.value
            node = node.below

    def __repr__(self) -> str:
        return "top -> [" + ", ".join(map(str, self)) + "]"


def is_balanced(text: str) -> bool:
    """Classic stack use case: are the brackets in `text` balanced?"""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: Stack[str] = Stack()
    for ch in text:
        if ch in "([{":
            stack.push(ch)
        elif ch in pairs:
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False
    return stack.is_empty()


def main() -> None:
    stack: Stack[int] = Stack()
    for value in (1, 2, 3):
        stack.push(value)
        print(f"push {value}  -> {stack}")

    print(f"peek     -> {stack.peek()}")
    print(f"pop      -> {stack.pop()}   now {stack}")
    print(f"size     -> {len(stack)}")

    print("\nBracket checker")
    for expr in ("(a + b) * [c - d]", "{[()]}", "(]", "((x)"):
        print(f"  {expr!r:<22} balanced={is_balanced(expr)}")

    print("\nEdge case: pop from an empty stack")
    try:
        Stack().pop()
    except IndexError as error:
        print(f"  IndexError: {error}")


if __name__ == "__main__":
    main()
