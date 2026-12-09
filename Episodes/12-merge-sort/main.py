"""
Episode 12 — Merge Sort
مرتب‌سازی ادغامی

Divide and conquer: split the list in half, sort each half
recursively, then MERGE the two sorted halves.
Always O(n log n): log n levels of splitting, O(n) merge work per level.
Stable, but needs O(n) extra memory.
"""

from __future__ import annotations


def merge(left: list[int], right: list[int]) -> list[int]:
    result: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= keeps the sort stable
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(nums: list[int], depth: int = 0, trace: bool = False) -> list[int]:
    indent = "  " * depth
    if len(nums) <= 1:
        return nums.copy()

    mid = len(nums) // 2
    if trace:
        print(f"{indent}split {nums} -> {nums[:mid]} {nums[mid:]}")
    left = merge_sort(nums[:mid], depth + 1, trace)
    right = merge_sort(nums[mid:], depth + 1, trace)
    merged = merge(left, right)
    if trace:
        print(f"{indent}merge {left} + {right} -> {merged}")
    return merged


def main() -> None:
    data = [38, 27, 43, 3, 9, 82, 10]
    print(f"input:  {data}\n")
    result = merge_sort(data, trace=True)
    print(f"\noutput: {result}\n")

    print("Edge cases")
    print(f"  empty       -> {merge_sort([])}")
    print(f"  one item    -> {merge_sort([5])}")
    print(f"  duplicates  -> {merge_sort([4, 1, 4, 1])}")
    print(f"  reversed    -> {merge_sort([5, 4, 3, 2, 1])}")


if __name__ == "__main__":
    main()
