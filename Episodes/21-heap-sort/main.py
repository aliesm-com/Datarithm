"""
Episode 21 — Heap Sort
مرتب‌سازی هیپی

1. Build a MAX-heap from the array in place — O(n).
2. Swap the root (largest) with the last item, shrink the heap by one,
   and sift the new root down — O(log n). Repeat n times.
Total O(n log n) in every case, O(1) extra memory. Not stable.
"""

from __future__ import annotations


def sift_down(arr: list[int], i: int, size: int) -> None:
    while True:
        largest = i
        for child in (2 * i + 1, 2 * i + 2):
            if child < size and arr[child] > arr[largest]:
                largest = child
        if largest == i:
            return
        arr[i], arr[largest] = arr[largest], arr[i]
        i = largest


def heap_sort(nums: list[int], trace: bool = False) -> list[int]:
    arr = nums.copy()
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):  # build max-heap
        sift_down(arr, i, n)
    if trace:
        print(f"  max-heap:       {arr}")

    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]  # largest goes to its final place
        sift_down(arr, 0, end)
        if trace:
            print(f"  move {arr[end]:>2} to end: {arr[:end]} | {arr[end:]}")
    return arr


def main() -> None:
    data = [4, 10, 3, 5, 1]
    print(f"input:  {data}")
    result = heap_sort(data, trace=True)
    print(f"output: {result}\n")

    print("Edge cases")
    print(f"  empty       -> {heap_sort([])}")
    print(f"  one item    -> {heap_sort([3])}")
    print(f"  duplicates  -> {heap_sort([2, 9, 2, 9, 1])}")
    print(f"  sorted      -> {heap_sort([1, 2, 3, 4])}")


if __name__ == "__main__":
    main()
