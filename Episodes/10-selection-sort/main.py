"""
Episode 10 — Selection Sort
مرتب‌سازی انتخابی

Repeatedly SELECT the smallest value from the unsorted part and
swap it to the front. Always O(n²) comparisons, but at most n - 1
swaps — useful when writes are expensive.
Not stable: equal values can change their relative order.
"""

from __future__ import annotations


def selection_sort(nums: list[int], trace: bool = False) -> list[int]:
    arr = nums.copy()
    n = len(arr)
    for start in range(n - 1):
        smallest = start
        for i in range(start + 1, n):
            if arr[i] < arr[smallest]:
                smallest = i
        if smallest != start:
            arr[start], arr[smallest] = arr[smallest], arr[start]
        if trace:
            print(f"  step {start + 1}: min={arr[start]} -> {arr[:start + 1]} | {arr[start + 1:]}")
    return arr


def selection_sort_pairs(items: list[tuple[int, str]]) -> list[tuple[int, str]]:
    """Same algorithm, sorting by the number only — to show it is not stable."""
    arr = items.copy()
    for start in range(len(arr) - 1):
        smallest = start
        for i in range(start + 1, len(arr)):
            if arr[i][0] < arr[smallest][0]:
                smallest = i
        arr[start], arr[smallest] = arr[smallest], arr[start]
    return arr


def main() -> None:
    data = [64, 25, 12, 22, 11]
    print(f"input:  {data}")
    result = selection_sort(data, trace=True)
    print(f"output: {result}\n")

    print("Edge cases")
    print(f"  empty      -> {selection_sort([])}")
    print(f"  one item   -> {selection_sort([4])}")
    print(f"  sorted     -> {selection_sort([1, 2, 3])}\n")

    cards = [(4, "A"), (4, "B"), (1, "C")]
    print("Stability check (sort by number only)")
    print(f"  input  {cards}")
    print(f"  output {selection_sort_pairs(cards)}   <- 4B now comes before 4A")


if __name__ == "__main__":
    main()
