"""
Episode 08 — Binary Search
جست‌وجوی دودویی

On a SORTED list, look at the middle element and throw away
the half that cannot contain the target. Each step halves the
search range, so it takes O(log n) steps instead of O(n).
"""

from __future__ import annotations


def binary_search(nums: list[int], target: int) -> int:
    """Return the index of target in sorted nums, or -1."""
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            low = mid + 1   # target is in the right half
        else:
            high = mid - 1  # target is in the left half
    return -1


def binary_search_traced(nums: list[int], target: int) -> int:
    low, high, step = 0, len(nums) - 1, 1
    while low <= high:
        mid = (low + high) // 2
        print(f"  step {step}: range [{low}..{high}]  mid={mid}  nums[mid]={nums[mid]}")
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
        step += 1
    return -1


def lower_bound(nums: list[int], target: int) -> int:
    """First index whose value is >= target (where target would be inserted)."""
    low, high = 0, len(nums)
    while low < high:
        mid = (low + high) // 2
        if nums[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


def linear_steps(nums: list[int], target: int) -> int:
    for i, value in enumerate(nums):
        if value == target:
            return i + 1
    return len(nums)


def binary_steps(nums: list[int], target: int) -> int:
    low, high, steps = 0, len(nums) - 1, 0
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if nums[mid] == target:
            break
        if nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return steps


def main() -> None:
    nums = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    print(f"nums = {nums}\n")

    print("Search 23")
    print(f"  -> index {binary_search_traced(nums, 23)}\n")

    print("Search 7 (not present)")
    print(f"  -> index {binary_search_traced(nums, 7)}")
    print(f"  7 would be inserted at index {lower_bound(nums, 7)}\n")

    print("Edge cases")
    print(f"  empty list      -> {binary_search([], 3)}")
    print(f"  first element   -> {binary_search(nums, 2)}")
    print(f"  last element    -> {binary_search(nums, 91)}\n")

    print("Worst-case steps: linear vs binary")
    for size in (10, 1_000, 1_000_000):
        data = list(range(size))
        target = size - 1
        print(f"  n={size:>9,}  linear={linear_steps(data, target):>9,}  "
              f"binary={binary_steps(data, target):>3}")


if __name__ == "__main__":
    main()
