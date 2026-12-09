"""
Episode 13 — Quick Sort
مرتب‌سازی سریع

Pick a PIVOT, partition the list so smaller values go left and
larger values go right, then sort both sides recursively.
Average O(n log n). Worst case O(n²) when the pivot is always the
smallest or largest value (e.g. sorted input with a last-element pivot);
a random pivot makes that very unlikely. Sorts in place.
"""

from __future__ import annotations

import random


def partition(arr: list[int], low: int, high: int) -> int:
    """Lomuto partition: pivot = arr[high]. Returns the pivot's final index."""
    pivot = arr[high]
    boundary = low  # everything left of `boundary` is < pivot
    for i in range(low, high):
        if arr[i] < pivot:
            arr[i], arr[boundary] = arr[boundary], arr[i]
            boundary += 1
    arr[boundary], arr[high] = arr[high], arr[boundary]
    return boundary


def quick_sort(
    nums: list[int], trace: bool = False, randomized: bool = False
) -> tuple[list[int], int]:
    """Return (sorted copy, number of comparisons)."""
    arr = nums.copy()
    comparisons = 0

    def sort(low: int, high: int) -> None:
        nonlocal comparisons
        if low >= high:
            return
        if randomized:
            r = random.randint(low, high)
            arr[r], arr[high] = arr[high], arr[r]
        comparisons += high - low
        p = partition(arr, low, high)
        if trace:
            print(f"  pivot {arr[p]:>2}: {arr[low:p]} [{arr[p]}] {arr[p + 1:high + 1]}")
        sort(low, p - 1)
        sort(p + 1, high)

    sort(0, len(arr) - 1)
    return arr, comparisons


def main() -> None:
    data = [10, 80, 30, 90, 40, 50, 70]
    print(f"input:  {data}")
    result, _ = quick_sort(data, trace=True)
    print(f"output: {result}\n")

    print("Edge cases")
    print(f"  empty       -> {quick_sort([])[0]}")
    print(f"  one item    -> {quick_sort([1])[0]}")
    print(f"  all equal   -> {quick_sort([2, 2, 2])[0]}\n")

    random.seed(5)
    n = 300
    sorted_input = list(range(n))
    _, fixed = quick_sort(sorted_input)
    _, rand = quick_sort(sorted_input, randomized=True)
    print(f"Comparisons on already sorted input, n={n}")
    print(f"  last-element pivot -> {fixed}  (worst case, O(n²))")
    print(f"  random pivot       -> {rand}   (about n log n)")


if __name__ == "__main__":
    main()
