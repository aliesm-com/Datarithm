"""
Episode 11 — Insertion Sort
مرتب‌سازی درجی

Like sorting cards in your hand: take the next value and slide it
left until it sits in the right place among the already sorted ones.
Worst case O(n²), but O(n) on an almost-sorted list. Stable and in place.
"""

from __future__ import annotations


def insertion_sort(nums: list[int], trace: bool = False) -> list[int]:
    arr = nums.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:  # shift bigger values one slot right
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        if trace:
            print(f"  insert {key:>2}: {arr[:i + 1]} | {arr[i + 1:]}")
    return arr


def count_shifts(nums: list[int]) -> int:
    arr, shifts = nums.copy(), 0
    for i in range(1, len(arr)):
        key, j = arr[i], i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            shifts += 1
        arr[j + 1] = key
    return shifts


def main() -> None:
    data = [12, 11, 13, 5, 6]
    print(f"input:  {data}")
    result = insertion_sort(data, trace=True)
    print(f"output: {result}\n")

    print("Edge cases")
    print(f"  empty       -> {insertion_sort([])}")
    print(f"  one item    -> {insertion_sort([9])}")
    print(f"  duplicates  -> {insertion_sort([2, 3, 2, 1])}\n")

    n = 100
    almost = list(range(n))
    almost[10], almost[11] = almost[11], almost[10]
    print(f"Shifts for n={n}")
    print(f"  sorted         -> {count_shifts(list(range(n)))}")
    print(f"  almost sorted  -> {count_shifts(almost)}")
    print(f"  reversed       -> {count_shifts(list(range(n, 0, -1)))}")


if __name__ == "__main__":
    main()
