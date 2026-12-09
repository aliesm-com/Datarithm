"""
Episode 09 — Bubble Sort
مرتب‌سازی حبابی

Walk through the list, swapping neighbours that are out of order.
After each pass the largest remaining value has "bubbled" to the end.
Worst case O(n²); with the early-exit flag, an already sorted list
takes only one pass — O(n).
"""

from __future__ import annotations


def bubble_sort(nums: list[int], trace: bool = False) -> list[int]:
    arr = nums.copy()
    n = len(arr)
    for done in range(n - 1):
        swapped = False
        for i in range(n - 1 - done):  # the last `done` items are already in place
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if trace:
            print(f"  pass {done + 1}: {arr}")
        if not swapped:  # no swaps -> already sorted, stop early
            break
    return arr


def count_comparisons(nums: list[int]) -> int:
    arr, n, comparisons = nums.copy(), len(nums), 0
    for done in range(n - 1):
        swapped = False
        for i in range(n - 1 - done):
            comparisons += 1
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
    return comparisons


def main() -> None:
    data = [5, 1, 4, 2, 8]
    print(f"input:  {data}")
    result = bubble_sort(data, trace=True)
    print(f"output: {result}\n")

    print("Edge cases")
    print(f"  empty        -> {bubble_sort([])}")
    print(f"  one item     -> {bubble_sort([7])}")
    print(f"  duplicates   -> {bubble_sort([3, 1, 3, 2, 1])}\n")

    n = 100
    print(f"Comparisons for n={n}")
    print(f"  already sorted -> {count_comparisons(list(range(n)))}   (best case, O(n))")
    print(f"  reversed       -> {count_comparisons(list(range(n, 0, -1)))}  (worst case, O(n²))")


if __name__ == "__main__":
    main()
