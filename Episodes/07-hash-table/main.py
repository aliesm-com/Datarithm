"""
Episode 07 — Hash Table
جدول درهم‌سازی

A hash function turns a key into a bucket index, so lookups jump
straight to the right place — O(1) on average.
Collisions (two keys, same bucket) are handled with chaining:
each bucket is a small list of (key, value) pairs.
When the table gets too full, it doubles and rehashes.
"""

from __future__ import annotations

from typing import Generic, Hashable, Iterator, Optional, TypeVar

K = TypeVar("K", bound=Hashable)
V = TypeVar("V")


class HashTable(Generic[K, V]):
    MAX_LOAD_FACTOR = 0.75

    def __init__(self, capacity: int = 4) -> None:
        self._buckets: list[list[tuple[K, V]]] = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key: K) -> int:
        return hash(key) % len(self._buckets)

    def put(self, key: K, value: V) -> None:
        bucket = self._buckets[self._index(key)]
        for i, (existing, _) in enumerate(bucket):
            if existing == key:
                bucket[i] = (key, value)  # update in place
                return
        bucket.append((key, value))
        self._size += 1
        if self.load_factor() > self.MAX_LOAD_FACTOR:
            self._resize(2 * len(self._buckets))

    def get(self, key: K, default: Optional[V] = None) -> Optional[V]:
        for existing, value in self._buckets[self._index(key)]:
            if existing == key:
                return value
        return default

    def remove(self, key: K) -> bool:
        bucket = self._buckets[self._index(key)]
        for i, (existing, _) in enumerate(bucket):
            if existing == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def load_factor(self) -> float:
        return self._size / len(self._buckets)

    def _resize(self, new_capacity: int) -> None:
        old_items = list(self.items())
        self._buckets = [[] for _ in range(new_capacity)]
        self._size = 0
        for key, value in old_items:
            self.put(key, value)

    def items(self) -> Iterator[tuple[K, V]]:
        for bucket in self._buckets:
            yield from bucket

    def __len__(self) -> int:
        return self._size

    def dump(self) -> None:
        for i, bucket in enumerate(self._buckets):
            print(f"  bucket {i}: {bucket}")


class IntKeyTable(HashTable[int, str]):
    """Uses key % capacity directly, so collisions are easy to see."""

    def _index(self, key: int) -> int:
        return key % len(self._buckets)


def main() -> None:
    print("Collisions with chaining (hash = key % 8)")
    table = IntKeyTable(capacity=8)
    for key, value in ((1, "one"), (9, "nine"), (2, "two")):
        table.put(key, value)
    table.dump()
    print(f"  get(9) -> {table.get(9)}   (1 and 9 share bucket 1)")

    print("\nGeneral table with automatic resizing")
    phone: HashTable[str, str] = HashTable()
    for name, number in (("ali", "0912"), ("sara", "0935"), ("reza", "0901"), ("mina", "0919")):
        phone.put(name, number)
        print(f"  put {name:<5} size={len(phone)} buckets={len(phone._buckets)} "
              f"load={phone.load_factor():.2f}")

    phone.put("ali", "0999")
    print(f"  update ali   -> {phone.get('ali')}")
    print(f"  remove reza  -> {phone.remove('reza')}, get -> {phone.get('reza')}")
    print(f"  missing key  -> {phone.get('nima', 'not found')}")


if __name__ == "__main__":
    main()
